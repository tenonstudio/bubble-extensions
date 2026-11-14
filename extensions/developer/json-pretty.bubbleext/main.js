function pretty({ input }) {
  return JSON.stringify(JSON.parse(input.text), null, 2);
}

module.exports = { pretty };
