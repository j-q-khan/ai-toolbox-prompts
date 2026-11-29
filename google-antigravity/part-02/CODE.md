# Full code: How to Use Google Antigravity to Build an App from One Prompt

Both prompts, the finished page files and a review checklist, written for this video (checked 2026-11-28). Nothing was downloaded, installed or run for this video. To keep a copy of a file: paste it into Notepad and save it with the box called Save as type set to All files, using the file name in its heading; on a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save. Put index.html and style.css in the same folder, then double-click index.html to open it in your browser.

### app-prompt.txt
```
/plan Build a one-page web app for a made-up bakery called Test Bakery, in this empty folder. Goal: a cake order page where I pick one of three cakes (Lemon Cake $18.00, Chocolate Cake $22.00, Carrot Cake $20.00), choose how many from 1 to 10, and see the total update. Files: index.html and style.css only, with the small script inside index.html, in plain HTML, CSS and JavaScript. No outside scripts, fonts, images, links or downloads, and no real names, emails or payments. When it's built, open the page in the built-in browser, choose 2 Lemon Cakes, check the total, and tell me what you saw.
```

### follow-up-prompt.txt
```
The total shows 36 instead of $36.00. Show every price and the total in US dollars with two decimal places, like $36.00. Change nothing else. Then check 2 Lemon Cakes in the built-in browser again and tell me the total you saw.
```

### index.html
```
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Test Bakery: order a cake</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <!-- A made-up bakery for practice. No real names, no payments, nothing sent anywhere. -->
  <main class="card">
    <h1>Test Bakery</h1>
    <p class="note">Pick a cake and how many. This is a practice page: nothing is ordered or paid for.</p>

    <label for="cake">Cake</label>
    <select id="cake">
      <option value="18">Lemon Cake ($18.00)</option>
      <option value="22">Chocolate Cake ($22.00)</option>
      <option value="20">Carrot Cake ($20.00)</option>
    </select>

    <label for="qty">How many (1 to 10)</label>
    <input id="qty" type="number" min="1" max="10" value="1">

    <p class="total">Total: <output id="total">$18.00</output></p>
  </main>

  <script>
    // Works out the total in the browser. Prices are in US dollars, shown with two decimal places.
    const cake = document.getElementById('cake');
    const qty = document.getElementById('qty');
    const total = document.getElementById('total');

    function update() {
      let n = Math.round(Number(qty.value));
      if (!Number.isFinite(n) || n < 1) n = 1;
      if (n > 10) n = 10;
      total.textContent = '$' + (Number(cake.value) * n).toFixed(2);
    }

    cake.addEventListener('change', update);
    qty.addEventListener('input', update);
    update();
  </script>
</body>
</html>
```

### style.css
```
/* Test Bakery practice page: plain CSS, no outside fonts or images. */
body {
  margin: 0;
  min-height: 100vh;
  display: grid;
  place-items: center;
  background: #fdf6ec;
  color: #2b2118;
  font-family: system-ui, sans-serif;
  font-size: 18px;
}

.card {
  width: min(90vw, 420px);
  padding: 24px;
  background: #ffffff;
  border: 2px solid #e8d9c4;
  border-radius: 12px;
}

h1 {
  margin: 0 0 8px;
  font-size: 28px;
}

.note {
  margin: 0 0 16px;
  color: #6b5a4a;
}

label {
  display: block;
  margin: 12px 0 4px;
  font-weight: 600;
}

select,
input {
  width: 100%;
  box-sizing: border-box;
  padding: 10px;
  font-size: 18px;
}

.total {
  margin: 20px 0 0;
  font-size: 24px;
  font-weight: 700;
}
```

### review-checklist.md
```
# Google Antigravity: build an app from one prompt, review checklist (facts checked 2026-11-28 on antigravity.google)

The App ships new versions several times a week. Before you rely on a line, open its source and check the date.

## 1. Before you send the prompt
- [ ] A new, empty folder (for example test-bakery-app), added as a project: New Project icon, Add Folder, Create
- [ ] The prompt starts with /plan, so the agent writes a plan and waits for your approval
- [ ] The prompt answers Google's four questions: the goal, the scope, the constraints, and how to check it's done
- [ ] When asked for a mode, pick Local mode
- [ ] The permissions picker in the message box says Default (or Request Review, if the terminal sandbox isn't available; on Windows the sandbox needs Windows 11 24H2 or later with the August 2026 update)

## 2. The plan
- [ ] If the agent asks you a question or two first, answer them; the plan comes after
- [ ] Open the Implementation Plan card and look for: the three cakes, the two files, no checkout or payment step
- [ ] Something off? Highlight the text or pick a plan step and add a comment (comments go with your next message)
- [ ] Click Proceed (no Proceed button? type proceed in the message box)
- [ ] If an updated plan comes back, check it again

## 3. While it builds
- [ ] If it asks to run a command outside the sandbox, look at the command first; not sure, don't approve it, and ask why
- [ ] If the browser subagent asks to allow actions on your own page, Yes, allow this time is enough
- [ ] Anything going wrong in the browser tab? The red Stop button at the bottom of the tab halts it

## 4. Check what it made
- [ ] The agent's report: 2 Lemon Cakes should come to $36.00
- [ ] Overview panel, Artifacts: open the Walkthrough (a summary of the changes; with /plan it's asked to include screenshots)
- [ ] Overview panel, Files: only index.html and style.css in the folder, nothing else
- [ ] Your folder doesn't use Git, so the Review row isn't the place to look for now

## 5. Fix one thing
- [ ] One follow-up prompt: what's wrong, what to change, "change nothing else", and the same browser check
- [ ] Heading the wrong way? Click Stop, then Revert on an earlier prompt, and send a clearer one

Sources: antigravity.google/docs/learn/prompting ; antigravity.google/docs/plan ; antigravity.google/docs/implementation-plan ; antigravity.google/docs/artifact-review ; antigravity.google/docs/walkthrough ; antigravity.google/docs/side-panel ; antigravity.google/docs/browser ; antigravity.google/docs/permissions ; antigravity.google/docs/sandbox
```
