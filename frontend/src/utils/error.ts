export function handleError(err: any) {
  console.error("ERROR:", err?.response?.data || err.message);

  alert(
    err?.response?.data?.detail ||
    "Something went wrong. Please try again."
  );
}