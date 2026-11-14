function count({ input }) {
  const text = input.text.trim();
  const words = text ? text.split(/\s+/u).length : 0;
  return words + " words · " + text.length + " characters";
}

module.exports = { count };
