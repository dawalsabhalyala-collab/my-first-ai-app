// --- REAL SOUND & CONFETTI ENGINE (NO EXTERNAL FILES NEEDED) ---
const AudioCtx = window.AudioContext || window.webkitAudioContext;
let audioCtx = null;

function playTone(freq, type, duration, vol = 0.15) {
  try {
    if (!audioCtx) audioCtx = new AudioCtx();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
    gain.gain.setValueAtTime(vol, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + duration);
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start();
    osc.stop(audioCtx.currentTime + duration);
  } catch (e) {}
}

function playWinFanfare() {
  [523, 659, 784, 1046].forEach((f, idx) => {
    setTimeout(() => playTone(f, "triangle", 0.28, 0.2), idx * 110);
  });
}

function playExplosion() {
  playTone(110, "sawtooth", 0.6, 0.35);
  setTimeout(() => playTone(65, "square", 0.7, 0.35), 80);
}

// --- TAB SWITCHER ---
function switchTab(id, btn) {
  playTone(600, "sine", 0.08, 0.08);
  document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.getElementById(id).classList.add('active');
  btn.classList.add('active');
}

// --- MODE 1: BILL ROULETTE ---
let friends = ["Rahul", "Sneha", "Aman", "Priya"];
const colors = ["#10B981", "#F59E0B", "#059669", "#D97706", "#34D399", "#B45309", "#047857", "#FBBF24"];
const billTwists = [
  "Poora Bill + Sabke liye Dessert! 🍨",
  "Aaj ka Poora Bill + 10% Tip! 💸",
  "Sirf Drinks & Starters ka Bill! 🍹",
  "Poora Bill + Agli baar ki Coffee bhi! ☕",
  "Aaj ka Poora Bill (No UPI excuses!) 💳"
];
let currentRotation = 0;
let isSpinning = false;

function renderFriends() {
  const container = document.getElementById("friend-chips");
  container.innerHTML = "";
  friends.forEach((f, idx) => {
    container.innerHTML += `<div class="chip">${f} <span onclick="removeFriend(${idx})">✕</span></div>`;
  });
  drawWheel();
}

function addFriend() {
  const input = document.getElementById("friend-name");
  const val = input.value.trim();
  if (!val || friends.length >= 8) return;
  friends.push(val);
  input.value = "";
  playTone(750, "sine", 0.08, 0.1);
  renderFriends();
}

function removeFriend(idx) {
  if (friends.length <= 2) return;
  friends.splice(idx, 1);
  renderFriends();
}

function drawWheel() {
  const ctx = document.getElementById("wheelCanvas").getContext("2d");
  ctx.clearRect(0, 0, 250, 250);
  const slice = (2 * Math.PI) / friends.length;
  friends.forEach((name, i) => {
    const start = i * slice;
    ctx.beginPath();
    ctx.moveTo(125, 125);
    ctx.arc(125, 125, 120, start, start + slice);
    ctx.fillStyle = colors[i % colors.length];
    ctx.fill();
    ctx.lineWidth = 2.5;
    ctx.strokeStyle = "#FFFFFF";
    ctx.stroke();

    ctx.save();
    ctx.translate(125, 125);
    ctx.rotate(start + slice / 2);
    ctx.textAlign = "right";
    ctx.fillStyle = "#FFFFFF";
    ctx.font = "bold 15px Segoe UI";
    ctx.fillText(name, 102, 5);
    ctx.restore();
  });
}

function spinBillWheel() {
  if (isSpinning) return;
  isSpinning = true;
  document.getElementById("spinBtn").disabled = true;
  const resBox = document.getElementById("bill-result");
  resBox.style.display = "none";

  // Tick-tick sound simulation during spin
  let tickDelay = 60;
  let elapsed = 0;
  function tickLoop() {
    if (elapsed >= 3600) return;
    playTone(900, "triangle", 0.03, 0.09);
    elapsed += tickDelay;
    tickDelay = Math.min(320, tickDelay * 1.08);
    setTimeout(tickLoop, tickDelay);
  }
  tickLoop();

  currentRotation += Math.floor(Math.random() * 360) + 1800;
  document.getElementById("wheelCanvas").style.transform = `rotate(${currentRotation}deg)`;

  setTimeout(() => {
    const norm = (360 - (currentRotation % 360) + 270) % 360;
    const loser = friends[Math.floor(norm / (360 / friends.length)) % friends.length];
    const twist = billTwists[Math.floor(Math.random() * billTwists.length)];
    playWinFanfare();
    resBox.style.display = "block";
    resBox.innerHTML = `🎯 ARROW RUKA: <strong>${loser.toUpperCase()}</strong> PAR!<br/>🔥 Saza: <strong>${twist}</strong>`;
    isSpinning = false;
    document.getElementById("spinBtn").disabled = false;
  }, 3850);
}

renderFriends();

// --- MODE 2: SPICY ADULT / PARTY TRUTH & DARE ---
const truths = [
  "🤫 Sach batao: Is table par baitha kaunsa dost sabse bada 'fake busy' banta hai jab bill dene ki baari aati hai?",
  "📱 Apne phone ki gallery ki 5th photo abhi sabko dikhao — no cheating!",
  "💘 Agar is table par kisi ek ke saath Goa trip par jaana ho toh kisko le jaoge aur kisko bilkul nahi?",
  "👀 Apne crush ya ex ka naam batao jo aaj bhi tumhari recent search mein aata hai!",
  "🤥 Aaj tak ka sabse bada jhooth jo tumne is group ke kisi member se bola hai?"
];

const dares = [
  "🔥 Waiter ko bulao aur bilkul serious face banake poochho: 'Bhaiya, kya aapke paas diet paani milega?'",
  "📸 Apne sabse ajeeb double-chin face ke saath selfie lo aur Instagram close friends par lagao!",
  "🎤 Apne left wale dost ka haath pakad kar 10 second tak romantic Bollywood dialogue bolo!",
  "📞 Apne contact list ke 7th number par call karke bolo: 'Bhai paise kab wapas kar raha hai?' aur cut kar do!",
  "🍋 Bina face banaye ek slice nimbu (ya mirchi) kha kar dikhao!"
];

const penalties = [
  "🍺 CHICKEN OUT PENALTY: Sabke liye ek-ek Cold Drink / Chai order karo!",
  "💸 CHICKEN OUT PENALTY: Aaj ki tip (₹100+) tumhari taraf se!",
  "📸 CHICKEN OUT PENALTY: Group ki ek funny reel/video tumhe shoot karni padegi!"
];

function nextPrompt(type) {
  playTone(type === "truth" ? 520 : 380, "triangle", 0.14, 0.14);
  const list = type === "truth" ? truths : (type === "dare" ? dares : penalties);
  document.getElementById("dare-text").innerText = list[Math.floor(Math.random() * list.length)];
}

// --- MODE 3: SMART TURN-BASED PASS THE BOMB ---
let bombInterval = null;
let bombRunning = false;
let currentHolderIdx = 0;

function handleBombClick() {
  const ui = document.getElementById("bomb-ui");
  const status = document.getElementById("bomb-status");
  const btn = document.getElementById("bomb-btn");
  const res = document.getElementById("bomb-result");
  const holderText = document.getElementById("bomb-player-display");

  // Agar game chal raha hai toh agle dost ko pass karo
  if (bombRunning) {
    currentHolderIdx = (currentHolderIdx + 1) % friends.length;
    const nextPerson = friends[currentHolderIdx];
    holderText.innerHTML = `💣 Bomb ab <strong>${nextPerson}</strong> ke paas hai!`;
    btn.innerText = `⚡ ${nextPerson}, Jaldi Pass Karo!`;
    playTone(720, "sine", 0.08, 0.15);
    return;
  }

  // Naya game start karo
  clearInterval(bombInterval);
  bombRunning = true;
  currentHolderIdx = Math.floor(Math.random() * friends.length);
  const starter = friends[currentHolderIdx];

  res.style.display = "none";
  ui.classList.add("bomb-pulse");
  status.innerText = "TICKING...";
  holderText.innerHTML = `💣 Bomb ab <strong>${starter}</strong> ke paas hai!`;
  btn.innerText = `⚡ ${starter}, Jaldi Pass Karo!`;

  const totalTime = Math.floor(Math.random() * 7000) + 6000;
  const startTime = Date.now();

  bombInterval = setInterval(() => {
    const left = totalTime - (Date.now() - startTime);
    if (left <= 0) {
      clearInterval(bombInterval);
      bombRunning = false;
      ui.classList.remove("bomb-pulse");
      status.innerText = "BOOM! 💥";
      const victim = friends[currentHolderIdx];
      holderText.innerHTML = `💀 BOMB PHATA: <strong style="color:#FCA5A5;">${victim.toUpperCase()}</strong> PAR!`;
      btn.innerText = "🔄 Play Again!";
      playExplosion();
      res.style.display = "block";
      res.innerHTML = `💥 DHAMAKA! <strong>${victim}</strong> ke haath mein bomb phata!<br/>🍨 Sabke liye <strong>Dessert ya Cold Coffee ${victim} ki taraf se!</strong>`;
    } else {
      const pitch = left < 2500 ? 880 : 440;
      playTone(pitch, "square", 0.06, 0.12);
    }
  }, 450);
}
