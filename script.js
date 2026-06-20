const display = document.querySelector("#display");
const buttons = document.querySelector(".buttons");

let expression = "";
let showingResult = false;

const operators = {
  "|": { precedence: 1, fn: (a, b) => a | b },
  "^": { precedence: 2, fn: (a, b) => a ^ b },
  "&": { precedence: 3, fn: (a, b) => a & b },
  "<<": { precedence: 4, fn: (a, b) => a << b },
  ">>": { precedence: 4, fn: (a, b) => a >> b },
  "+": { precedence: 5, fn: (a, b) => a + b },
  "-": { precedence: 5, fn: (a, b) => a - b },
  "*": { precedence: 6, fn: (a, b) => a * b },
  "/": { precedence: 6, fn: (a, b) => a / b },
};

function updateDisplay(value) {
  display.textContent = value || "0";
}

function tokenize(input) {
  const tokens = [];
  let index = 0;

  while (index < input.length) {
    const char = input[index];

    if (/\s/.test(char)) {
      index += 1;
      continue;
    }

    if (/\d|\./.test(char)) {
      let number = char;
      index += 1;

      while (index < input.length && /[\d.]/.test(input[index])) {
        number += input[index];
        index += 1;
      }

      if (!/^\d+(\.\d*)?$|^\.\d+$/.test(number)) {
        throw new Error("Invalid number");
      }

      tokens.push({ type: "number", value: Number(number) });
      continue;
    }

    const twoCharOperator = input.slice(index, index + 2);
    if (operators[twoCharOperator]) {
      tokens.push({ type: "operator", value: twoCharOperator });
      index += 2;
      continue;
    }

    if (operators[char]) {
      const previous = tokens[tokens.length - 1];
      const unarySign = (char === "+" || char === "-") && (!previous || previous.type === "operator");

      if (unarySign) {
        tokens.push({ type: "number", value: 0 });
      }

      tokens.push({ type: "operator", value: char });
      index += 1;
      continue;
    }

    throw new Error("Invalid character");
  }

  return tokens;
}

function applyOperator(values, operator) {
  if (values.length < 2) {
    throw new Error("Missing value");
  }

  const right = values.pop();
  const left = values.pop();
  const result = operators[operator].fn(left, right);

  if (!Number.isFinite(result)) {
    throw new Error("Invalid result");
  }

  values.push(result);
}

function calculate(input) {
  const tokens = tokenize(input);
  const values = [];
  const pendingOperators = [];

  for (const token of tokens) {
    if (token.type === "number") {
      values.push(token.value);
      continue;
    }

    while (
      pendingOperators.length &&
      operators[pendingOperators[pendingOperators.length - 1]].precedence >= operators[token.value].precedence
    ) {
      applyOperator(values, pendingOperators.pop());
    }

    pendingOperators.push(token.value);
  }

  while (pendingOperators.length) {
    applyOperator(values, pendingOperators.pop());
  }

  if (values.length !== 1) {
    throw new Error("Invalid expression");
  }

  const result = values[0];
  return Number.isInteger(result) ? String(result) : String(Number(result.toFixed(10)));
}

buttons.addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (!button) return;

  const action = button.dataset.action;
  const value = button.dataset.value;

  if (action === "clear") {
    expression = "";
    showingResult = false;
    updateDisplay(expression);
    return;
  }

  if (action === "equals") {
    try {
      expression = calculate(expression);
      showingResult = true;
      updateDisplay(expression);
    } catch {
      expression = "";
      showingResult = false;
      updateDisplay("Error");
    }
    return;
  }

  if (showingResult && /[\d.]/.test(value)) {
    expression = "";
  }

  showingResult = false;
  expression += value;
  updateDisplay(expression);
});

document.addEventListener("keydown", (event) => {
  const allowedKeys = "0123456789.+-*/&|^";

  if (allowedKeys.includes(event.key)) {
    expression += event.key;
    showingResult = false;
    updateDisplay(expression);
    return;
  }

  if (event.key === "Enter" || event.key === "=") {
    document.querySelector('[data-action="equals"]').click();
    return;
  }

  if (event.key === "Backspace") {
    expression = expression.slice(0, -1);
    showingResult = false;
    updateDisplay(expression);
    return;
  }

  if (event.key === "Escape") {
    document.querySelector('[data-action="clear"]').click();
  }
});
