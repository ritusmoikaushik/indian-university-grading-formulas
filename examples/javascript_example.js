/**
 * Convert a CGPA to a percentage using the Indian University Grading Formulas dataset.
 *
 * Run from the repo root:
 *   node examples/javascript_example.js
 */

const fs = require("fs");
const path = require("path");

const datasetPath = path.join(__dirname, "..", "universities.json");
const data = JSON.parse(fs.readFileSync(datasetPath, "utf-8"));

function cgpaToPercentage(university, cgpa) {
  // Linear formula: percentage = a * cgpa - b
  return university.a * cgpa - university.b;
}

console.log(`Dataset version ${data.version}, last updated ${data.last_updated}`);
console.log(`${data.count} universities loaded.\n`);

const cgpa = 8.4;
for (const slug of ["vtu", "mumbai-university", "anna-university", "du"]) {
  const uni = data.universities[slug];
  const pct = cgpaToPercentage(uni, cgpa).toFixed(2);
  console.log(
    `${cgpa} CGPA at ${uni.short.padEnd(20)} = ${pct.padStart(6)}%   (${uni.formula})`
  );
}
