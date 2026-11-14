function slugify({ input }) {
  const slug = input.text
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .trim()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
  return slug || input.text.trim().toLowerCase().replace(/\s+/g, "-");
}

module.exports = { slugify };
