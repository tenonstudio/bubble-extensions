function lines(text) {
  return text.replace(/\r\n?/g, "\n").split("\n");
}

function blockquote({ input }) {
  return lines(input.text).map((line) => "> " + line).join("\n");
}

function codeBlock({ input }) {
  const fence = input.text.includes("```") ? "~~~" : "```";
  return fence + "\n" + input.text + "\n" + fence;
}

function bulletList({ input }) {
  return lines(input.text).map((line) => "- " + line).join("\n");
}

module.exports = { blockquote, codeBlock, bulletList };
