export function getHoistingDemo(): string {
  return describeHoisting();

  function describeHoisting(): string {
    return "Function declarations are hoisted within their scope.";
  }
}
