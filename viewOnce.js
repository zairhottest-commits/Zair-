const { downloadContentFromMessage } = require("@whiskeysockets/baileys");

function unwrapViewOnce(msg) {
  let m = msg?.message;
  if (!m || typeof m !== "object") return { inner: null, isViewOnce: false };

  let isViewOnce = false;

  for (let step = 0; step < 8; step++) {
    if (!m || typeof m !== "object") break;

    if (m.viewOnceMessage?.message) {
      isViewOnce = true;
      m = m.viewOnceMessage.message;
      continue;
    }
    if (m.viewOnceMessageV2?.message) {
      isViewOnce = true;
      m = m.viewOnceMessageV2.message;
      continue;
    }
    if (m.viewOnceMessageV2Extension?.message) {
      isViewOnce = true;
      m = m.viewOnceMessageV2Extension.message;
      continue;
    }
    if (m.viewOnceMessageV3?.message) {
      isViewOnce = true;
      m = m.viewOnceMessageV3.message;
      continue;
    }
    if (m.ephemeralMessage?.message) {
      m = m.ephemeralMessage.message;
      continue;
    }
    if (m.documentWithCaptionMessage?.message) {
      m = m.documentWithCaptionMessage.message;
      continue;
    }
    break;
  }

  const hasMediaViewOnceFlag = Boolean(
    m?.imageMessage?.viewOnce ||
      m?.videoMessage?.viewOnce ||
      m?.audioMessage?.viewOnce
  );

  return {
    inner: m,
    isViewOnce: isViewOnce || hasMediaViewOnceFlag,
  };
}

function extractViewOnceMedia(inner) {
  if (!inner || typeof inner !== "object") return null;

  if (inner.imageMessage) {
    return {
      kind: "image",
      media: inner.imageMessage,
      caption: inner.imageMessage.caption || "",
    };
  }

  if (inner.videoMessage) {
    return {
      kind: "video",
      media: inner.videoMessage,
      caption: inner.videoMessage.caption || "",
    };
  }

  if (inner.audioMessage) {
    return {
      kind: "audio",
      media: inner.audioMessage,
      ptt: Boolean(inner.audioMessage.ptt),
      mimetype: inner.audioMessage.mimetype || "audio/ogg; codecs=opus",
    };
  }

  return null;
}

async function downloadMediaBuffer(mediaObj, kind) {
  const stream = await downloadContentFromMessage(mediaObj, kind);
  const chunks = [];
  for await (const chunk of stream) {
    chunks.push(chunk);
  }
  return Buffer.concat(chunks);
}

function resolveSender(msg) {
  return (
    msg?.key?.participantAlt ||
    msg?.key?.remoteJidAlt ||
    msg?.key?.participant ||
    msg?.key?.remoteJid ||
    "Unknown"
  );
}

async function handleViewOnce(sock, msg, selfJid) {
  try {
    if (!sock || !msg || !msg.message || !selfJid) return false;
    if (msg.key?.fromMe) return false;

    const { inner, isViewOnce } = unwrapViewOnce(msg);
    if (!isViewOnce || !inner) return false;

    const mediaInfo = extractViewOnceMedia(inner);
    if (!mediaInfo) return false;

    const buffer = await downloadMediaBuffer(mediaInfo.media, mediaInfo.kind);
    if (!buffer || !buffer.length) return false;

    const sender = resolveSender(msg);
    const sourceLine = `\n👤 Kutoka: ${sender}`;

    if (mediaInfo.kind === "image") {
      await sock.sendMessage(selfJid, {
        image: buffer,
        caption: mediaInfo.caption
          ? `${mediaInfo.caption}${sourceLine}`
          : `👁️ View-Once${sourceLine}`,
      });
      return true;
    }

    if (mediaInfo.kind === "video") {
      await sock.sendMessage(selfJid, {
        video: buffer,
        caption: mediaInfo.caption
          ? `${mediaInfo.caption}${sourceLine}`
          : `👁️ View-Once${sourceLine}`,
      });
      return true;
    }

    if (mediaInfo.kind === "audio") {
      await sock.sendMessage(selfJid, {
        audio: buffer,
        ptt: mediaInfo.ptt,
        mimetype: mediaInfo.mimetype,
      });
      return true;
    }

    return false;
  } catch (err) {
    console.log("❌ Kosa kwenye viewOnce.js:", err?.message || err);
    return false;
  }
}

module.exports = { handleViewOnce };
