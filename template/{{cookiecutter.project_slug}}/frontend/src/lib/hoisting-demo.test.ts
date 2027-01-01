import { describe, expect, it } from "vitest";
import { getHoistingDemo } from "./hoisting-demo";

describe("JavaScript function hoisting", () => {
  it("allows a function declaration to be called before its source position", () => {
    expect(getHoistingDemo()).toBe("Function declarations are hoisted within their scope.");
  });
});
