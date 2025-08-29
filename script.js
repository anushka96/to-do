// Fun emojis for choices
const EMOJIS = { rock: '🪨', paper: '📄', scissors: '✂️' };
const CHOICES = ['rock', 'paper', 'scissors'];
let playerScore = 0;
let computerScore = 0;

const playerScoreSpan = document.getElementById('player-score');
const computerScoreSpan = document.getElementById('computer-score');
const resultDiv = document.getElementById('result');
const playAgainBtn = document.getElementById('play-again');
const choiceButtons = document.querySelectorAll('.choice');

function getComputerChoice() {
    return CHOICES[Math.floor(Math.random() * CHOICES.length)];
}

function determineWinner(player, computer) {
    if (player === computer) return 'tie';
    if (
        (player === 'rock' && computer === 'scissors') ||
        (player === 'paper' && computer === 'rock') ||
        (player === 'scissors' && computer === 'paper')
    ) return 'win';
    return 'lose';
}

function showResult(player, computer, outcome) {
    let msg = `You chose ${EMOJIS[player]}<br>Computer chose ${EMOJIS[computer]}<br>`;
    if (outcome === 'win') {
        msg += '<span style="color:#f7b42c;font-weight:bold;">🎉 You win!</span>';
        // Trigger confetti when user wins
        if (window.confetti) {
            confetti({
                particleCount: 120,
                spread: 70,
                origin: { y: 0.6 }
            });
        }
    } else if (outcome === 'lose') {
        msg += '<span style="color:#fc575e;font-weight:bold;">😢 You lose!</span>';
    } else {
        msg += '<span style="color:#2d8f85;font-weight:bold;">😎 It\'s a tie!</span>';
    }
    resultDiv.innerHTML = msg;
}

function updateScore() {
    playerScoreSpan.textContent = `You: ${playerScore}`;
    computerScoreSpan.textContent = `Computer: ${computerScore}`;
}

choiceButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        const playerChoice = btn.getAttribute('data-choice');
        const computerChoice = getComputerChoice();
        const outcome = determineWinner(playerChoice, computerChoice);
        if (outcome === 'win') playerScore++;
        else if (outcome === 'lose') computerScore++;
        showResult(playerChoice, computerChoice, outcome);
        updateScore();
    });
});

playAgainBtn.addEventListener('click', () => {
    resultDiv.innerHTML = '';
});

// Initial score display
updateScore();
