function encode({ input }) {
  return Buffer.from(input.text, "utf8").toString("base64");
}

function decode({ input }) {
  return Buffer.from(input.text.replace(/\s+/g, ""), "base64").toString("utf8");
}

module.exports = { encode, decode };
