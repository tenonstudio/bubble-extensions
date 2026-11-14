function encode({ input }) {
  return encodeURIComponent(input.text);
}

function decode({ input }) {
  return decodeURIComponent(input.text);
}

module.exports = { encode, decode };
