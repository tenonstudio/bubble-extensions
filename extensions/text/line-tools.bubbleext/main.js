function splitLines(text) {
  return text.replace(/\r\n?/g, "\n").split("\n");
}

function sortLines({ input }) {
  return splitLines(input.text).sort((a, b) => a.localeCompare(b)).join("\n");
}

function dedupeLines({ input }) {
  return Array.from(new Set(splitLines(input.text))).join("\n");
}

function reverseLines({ input }) {
  return splitLines(input.text).reverse().join("\n");
}

module.exports = { sortLines, dedupeLines, reverseLines };
