<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Typing Game</title>
<style>
  body { font-family: monospace; background: #111; color: #eee; max-width: 700px; margin: 60px auto; padding: 0 20px; }
  #target { font-size: 1.3em; margin: 20px 0; min-height: 3em; }
  input { width: 100%; font-size: 1.1em; padding: 10px; background: #222; color: #eee; border: 1px solid #555; box-sizing: border-box; }
  button { margin-top: 15px; padding: 10px 20px; font-size: 1em; cursor: pointer; }
  #result { margin-top: 20px; color: #9f9; }
</style>
</head>
<body>
<h1>Typing Game</h1>
<div id="target"></div>
<input id="typed" placeholder="Type the line here, then press Enter" autocomplete="off">
<div id="result"></div>
<button id="restart" style="display:none" onclick="start()">Play again</button>

<script>
// Put your own lines here, one string per line
const lines = [
  "To the tempo of your uptight
Is the flicker of a street light
You know this moment don't ya

And time is strangely calm now
'Cause everybody's gone it's
Just you and your anger

Oh golden boy don't act like you were kind
You were mine but you were awful every time

So don't tell them what you told me
Don't hold me like you know me
I would rather burn forever

But you should know that I died slow
Running through the halls of your haunted home
And the toughest part is that we both know
What to happened to you
Why you're out on your own
Merry Christmas, please don't call

You really left me on the line kid
Holding all your baggage
You know I'm not your father
Who says welcome to your uptight
While it flickers like a street light
He flickers through your damage

Oh golden boy you shined a light on our home
And at your best you were magic we were sold
But don't tell em what you told me
Don't even tell em that you know me
I would rather burn forever

But you should know that I died slow
Running through the halls of your haunted home
And the toughest part is that we both know
What happened to you
Why you're out on your own
Merry Christmas
Please don't call

One ticket out of your heavy gaze
I want one ticket off of your carousel
I want one ticket out of your heavy gaze
I want one ticket off of your carousel

But you should know that I die slow
Running through the halls of your haunted home
And the toughest part is that we both know
What happened to you
Why you're out on your own
Merry Christmas
Please don't call
Merry Christmas
I'm not yours at all
Merry Christmas
Please don't call me

Please don't call me
Please don't call me
Please don't call me",
];

let index, mistakes, startTime, totalTime, totalMistakes;
const target = document.getElementById("target");
const input = document.getElementById("typed");
const result = document.getElementById("result");
const restart = document.getElementById("restart");

function start() {
  index = 0;
  mistakes = 0;
  totalMistakes = 0;
  totalTime = 0;
  restart.style.display = "none";
  result.textContent = "";
  input.disabled = false;
  input.value = "";
  input.focus();
  showLine();
}

function showLine() {
  target.textContent = lines[index];
  input.value = "";
  startTime = Date.now();
}

input.addEventListener("keydown", (e) => {
  if (e.key !== "Enter") return;
  const line = lines[index];
  const typed = input.value;

  totalTime += (Date.now() - startTime) / 1000;

  let errors = 0;
  for (let i = 0; i < Math.max(line.length, typed.length); i++) {
    if (line[i] !== typed[i]) errors++;
  }
  totalMistakes += errors;
  result.textContent = errors === 0 ? "Perfect!" : `Mistakes on this line: ${errors}`;

  index++;
  if (index < lines.length) {
    setTimeout(() => { result.textContent = ""; showLine(); }, 800);
  } else {
    const words = lines.join(" ").split(/\s+/).length;
    const wpm = totalTime ? Math.round((words / totalTime) * 60) : 0;
    target.textContent = "Done!";
    input.disabled = true;
    result.textContent = `Time: ${totalTime.toFixed(1)}s | Speed: ${wpm} WPM | Total mistakes: ${totalMistakes}`;
    restart.style.display = "inline-block";
  }
});

start();
</script>
</body>
</html>
