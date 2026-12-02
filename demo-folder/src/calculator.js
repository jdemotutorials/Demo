
// Simple JavaScript Calculator

function add(a, b) {
    return a + b;
}

function subtract(a, b) {
    return a - b;
}

function multiply(a, b) {
    return a * b;
}

function divide(a, b) {
    if (b === 0) {
        return "Error: Cannot divide by zero.";
    }
    return a / b;
}

// Calculator inputs
const num1 = 20;
const num2 = 5;

// Perform calculations
console.log("===== SIMPLE CALCULATOR =====");
console.log("First Number:", num1);
console.log("Second Number:", num2);

console.log("-----------------------------");
console.log("Addition:", add(num1, num2));
console.log("Subtraction:", subtract(num1, num2));
console.log("Multiplication:", multiply(num1, num2));
console.log("Division:", divide(num1, num2));
console.log("-----------------------------");
console.log("Calculator finished!");
