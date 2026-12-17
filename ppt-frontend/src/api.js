function getFilename(header) {
  if (!header) return "presentation.pptx";

  // FastAPI uses filename*=utf-8''... for names with spaces or non-ASCII text.
  const encoded = header.match(/filename\*=utf-8''([^;]+)/i);
  if (encoded) return decodeURIComponent(encoded[1]);

  const plain = header.match(/filename="?([^";]+)"?/i);
  return plain ? plain[1] : "presentation.pptx";
}

async function getErrorMessage(response) {
  try {
    const { detail } = await response.json();
    if (typeof detail === "string") return detail;
    // Validation errors (422) arrive as a list.
    if (Array.isArray(detail)) return detail.map((d) => d.msg).join(", ");
  } catch {
    // The body was not JSON.
  }
  return `Request failed with status ${response.status}.`;
}

export async function generatePresentation(topic, slideCount, signal) {
  const response = await fetch("/generate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ topic, slide_count: slideCount }),
    signal,
  });

  if (!response.ok) throw new Error(await getErrorMessage(response));

  return {
    blob: await response.blob(),
    filename: getFilename(response.headers.get("Content-Disposition")),
  };
}
