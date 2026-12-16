const {
  default: makeWASocket,
  useMultiFileAuthState,
  DisconnectReason,
  fetchLatestBaileysVersion,
  downloadMediaMessage,
} = require("@whiskeysockets/baileys");
const pino = require("pino");
const readline = require("readline");
const { handleViewOnce } = require("./viewOnce");

const BOT_NAME = "🐦‍🔥ZAIR 🔥";
const AUTH_DIR = "./auth_info";

const messageStore = new Map();

function askQuestion(query) {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });
  return new Promise((resolve) =>
    rl.question(query, (ans) => {
      rl.close();
      resolve(ans.trim());
    })
  );
}

function getSelfJid(sock) {
  const rawId = sock?.user?.id || sock?.user?.lid || "";
  if (!rawId) return null;
  const clean = rawId.split(":")[0];
  if (!clean) return null;
  return clean.includes("@") ? clean : `${clean}@s.whatsapp.net`;
}

function extractText(message) {
  if (!message) return "";
  const m =
    message.ephemeralMessage?.message ||
    message.viewOnceMessage?.message ||
    message.viewOnceMessageV2?.message ||
    message.viewOnceMessageV2Extension?.message ||
    message;

  return (
    m.conversation ||
    m.extendedTextMessage?.text ||
    m.imageMessage?.caption ||
    m.videoMessage?.caption ||
    ""
  );
}

async function startBot() {
  const { state, saveCreds } = await useMultiFileAuthState(AUTH_DIR);
  const { version } = await fetchLatestBaileysVersion();

  const sock = makeWASocket({
    version,
    logger: pino({ level: "silent" }),
    auth: state,
    printQRInTerminal: false,
    browser: ["Ubuntu", "Chrome", "20.0.04"],
  });

  if (!sock.authState.creds.registered) {
    const phone = await askQuestion(
      "📱 Weka namba ya WhatsApp ya bot (mfano 255712345678): "
    );
    const cleanPhone = phone.replace(/[^0-9]/g, "");
    if (cleanPhone) {
      setTimeout(async () => {
        try {
          const code = await sock.requestPairingCode(cleanPhone);
          console.log(`🔑 Pairing Code yako: ${code}`);
        } catch (err) {
          console.log("❌ Kosa kuomba Pairing Code:", err?.message || err);
        }
      }, 2000);
    }
  }

  sock.ev.on("creds.update", saveCreds);

  sock.ev.on("connection.update", async (update) => {
    const { connection, lastDisconnect } = update;
    if (connection === "open") {
      console.log(`✅ ${BOT_NAME} limeunganishwa kikamilifu!`);
    } else if (connection === "close") {
      const code = lastDisconnect?.error?.output?.statusCode;
      const loggedOut = code === DisconnectReason.loggedOut;
      console.log(`⚠️ Muunganisho umefungwa (code: ${code || "unknown"})`);
      if (!loggedOut) {
        setTimeout(() => startBot(), 2500);
      } else {
        console.log(
          "❌ Kikao kimefutwa (logged out). Futa ./auth_info ukiunganisha tena."
        );
      }
    }
  });

  sock.ev.on("messages.upsert", async ({ messages, type }) => {
    if (type !== "notify" && type !== "append") return;

    const selfJid = getSelfJid(sock);

    for (const msg of messages || []) {
      // DM_VO_TRACE
      const jid = msg?.key?.remoteJid || "";
      if (!msg?.key?.fromMe && jid && !jid.endsWith("@g.us") && jid !== "status@broadcast") {
        console.log("📩 DM Event:", {
          id: msg?.key?.id,
          from: jid,
          hasMessage: Boolean(msg?.message),
          keys: msg?.message ? Object.keys(msg.message) : [],
          stubType: msg?.messageStubType || null,
        });
      }
      
      
      // VO_DEBUG_LOG
      const rawVoCheck = Boolean(
        msg?.message?.viewOnceMessage ||
        msg?.message?.viewOnceMessageV2 ||
        msg?.message?.viewOnceMessageV2Extension ||
        msg?.message?.viewOnceMessageV3 ||
        msg?.message?.ephemeralMessage?.message?.viewOnceMessage ||
        msg?.message?.ephemeralMessage?.message?.viewOnceMessageV2
      );
      if (rawVoCheck || msg?.messageStubType) {
        console.log("🔎 VO/Stub event:", {
          id: msg?.key?.id,
          from: msg?.key?.remoteJid,
          participant: msg?.key?.participant,
          hasMessage: Boolean(msg?.message),
          keys: msg?.message ? Object.keys(msg.message) : [],
          stubType: msg?.messageStubType || null,
        });
      }
      if (!msg || !msg.message) continue;

      const msgId = msg.key?.id;
      if (msgId) {
        messageStore.set(msgId, {
          key: msg.key,
          message: msg.message,
          text: extractText(msg.message),
        });
      }

      if (msg.key?.fromMe) continue;
      if (!selfJid) continue;

      const sentViaModule = await handleViewOnce(sock, msg, selfJid);
      if (sentViaModule) {
        console.log("✅ View-Once imetumwa SAIR (You)");
        continue;
      }

      const m = msg.message || {};
      const voWrapper =
        m.viewOnceMessage?.message ||
        m.viewOnceMessageV2?.message ||
        m.viewOnceMessageV2Extension?.message ||
        m.viewOnceMessageV3?.message ||
        null;

      const voMedia =
        voWrapper?.imageMessage || voWrapper?.videoMessage || null;

      if (voMedia) {
        try {
          const wrappedMsg = {
            key: msg.key,
            message: voWrapper.imageMessage
              ? { imageMessage: voMedia }
              : { videoMessage: voMedia },
          };
          const buffer = await downloadMediaMessage(
            wrappedMsg,
            "buffer",
            {},
            { logger: sock.logger, reuploadRequest: sock.updateMediaMessage }
          );
          const sender =
            msg.key?.participantAlt ||
            msg.key?.remoteJidAlt ||
            msg.key?.participant ||
            msg.key?.remoteJid ||
            "Unknown";

          if (voWrapper.imageMessage) {
            await sock.sendMessage(selfJid, {
              image: buffer,
              caption: `👁️ *${BOT_NAME} - View-Once*\n👤 Kutoka: ${sender}`,
            });
          } else {
            await sock.sendMessage(selfJid, {
              video: buffer,
              caption: `👁️ *${BOT_NAME} - View-Once*\n👤 Kutoka: ${sender}`,
            });
          }
          console.log("✅ View-Once imetumwa SAIR (You)");
        } catch (err) {
          console.log("❌ Kosa kupakua View-Once:", err?.message || err);
        }
      }
    }
  });

  sock.ev.on("messages.update", async (updates) => {
    const selfJid = getSelfJid(sock);
    if (!selfJid) return;

    for (const item of updates || []) {
      const update = item?.update || {};
      const isDeleted =
        update.message === null ||
        update.protocolMessage?.type === 0 ||
        item?.key?.remoteJid === "status@broadcast";

      if (!isDeleted) continue;

      const targetId = item?.key?.id;
      const saved = targetId ? messageStore.get(targetId) : null;
      if (!saved || saved.key?.fromMe) continue;

      const who =
        saved.key?.participantAlt ||
        saved.key?.remoteJidAlt ||
        saved.key?.participant ||
        saved.key?.remoteJid ||
        "Unknown";

      if (saved.text) {
        await sock
          .sendMessage(selfJid, {
            text: `🛡️ *${BOT_NAME} - Anti-Delete*\n👤 Aliyefuta: ${who}\n💬 Ujumbe: ${saved.text}`,
          })
          .catch(() => {});
      }
    }
  });
}

startBot().catch((err) => {
  console.error("❌ Hitilafu ya kuanzisha bot:", err);
});
