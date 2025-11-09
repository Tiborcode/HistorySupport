document.getElementById("submitQuiz").addEventListener("click", () => {
  const cards = document.querySelectorAll(".question-card");
  const resultDiv = document.getElementById("result");

  let score = 0;
  let total = cards.length;
  let output = "<h3>Eredmény:</h3><ul>";

  cards.forEach((card, index) => {
    const correctAnswer = card.dataset.correct; // ✅ comes from data-correct
    const selected = card.querySelector("input[type='radio']:checked");

    card.classList.remove("correct", "incorrect");

    console.log(correctAnswer[3])
    console.log(`Question ${index + 1} → Correct: ${correctAnswer}`);
    console.log(`Selected: ${selected ? selected.value : "None"}`);

    if (selected && selected.value === correctAnswer[3]) {
      score++;
      output += `<li><strong>${index + 1}.</strong> Helyes! (${correctAnswer})</li>`;
      card.classList.add("correct");
    } else {
      output += `<li><strong>${index + 1}.</strong> Helytelen. Helyes válasz: ${correctAnswer}</li>`;
      card.classList.add("incorrect");
    }
  });

  output += `</ul><p><strong>Összesen: ${score} / ${total}</strong></p>`;
  resultDiv.innerHTML = output;
});




