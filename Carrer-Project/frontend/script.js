// Simple frontend logic for demo (replace with backend API call for real prediction)
document.getElementById('careerForm').addEventListener('submit', async function(e) {
  e.preventDefault();
  // Get form values
  const age = parseInt(document.querySelector('input[name="age"]').value);
  const education = document.querySelector('select[name="education"]').value;
  // Get selected skills (multiple, from checkboxes)
  const skills = Array.from(document.querySelectorAll('input[name="skills"]:checked')).map(cb => cb.value);
  // Get selected interest (single)
  const interest = document.getElementById('interests').value;
  const interests = interest ? [interest] : [];

  // Animation for loading
  const resultSection = document.getElementById('resultSection');
  const careerResult = document.getElementById('careerResult');
  careerResult.innerHTML = '<div class="loader"></div> <span style="font-size:1.1rem;">Analyzing...</span>';
  resultSection.style.display = 'block';

  try {
    const response = await fetch('http://127.0.0.1:5000/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ age, education, skills, interests })
    });
    if (!response.ok) throw new Error('Prediction failed');
    const data = await response.json();
    careerResult.innerHTML = `<span style="font-size:2rem;">${data.career}</span>`;
  } catch (err) {
    careerResult.innerHTML = `<span style='color:red;'>Error: ${err.message}</span>`;
  }
});

// Loader animation
const style = document.createElement('style');
style.innerHTML = `
.loader {
  border: 4px solid #f3f3f3;
  border-top: 4px solid #2575fc;
  border-radius: 50%;
  width: 32px;
  height: 32px;
  animation: spin 1s linear infinite;
  display: inline-block;
  vertical-align: middle;
  margin-right: 10px;
}
@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}`;
document.head.appendChild(style);
