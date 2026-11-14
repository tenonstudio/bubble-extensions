function uppercase({ input }) {
  return input.text.toUpperCase();
}

function lowercase({ input }) {
  return input.text.toLowerCase();
}

function titleCase({ input }) {
  return input.text
    .toLowerCase()
    .replace(/(^|[\s\-_/])(\p{L})/gu, (_match, prefix, letter) => prefix + letter.toUpperCase());
}

module.exports = { uppercase, lowercase, titleCase };
