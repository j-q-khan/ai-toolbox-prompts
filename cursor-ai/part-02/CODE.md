# Full code: Cursor AI Agent: Build a Website From One Prompt and Undo What You Don't Want

The site prompt, the undo test prompt and the finished site, written for this video from Cursor's docs (checked 2026-11-28). Nothing was generated, run or tested in Cursor for this video; the site files are plain HTML and CSS with no scripts and no outside links. To keep a copy of any file: paste it into Notepad and save it with the box called Save as type set to All files, using the file name shown; on a Mac, open TextEdit, choose Format, then Make Plain Text, before you paste and save. Put index.html and style.css in the same folder, then double-click index.html to open it in your browser.

### site-prompt.txt
```
Build a one-page website for a made-up bakery called Test Bakery. Use two files: index.html and style.css. Plain HTML and CSS only: no JavaScript, nothing from the internet. Include a header with the name and a tagline, a Menu with three items and US dollar prices, Opening hours, and Contact: 12 Example Street, test@example.com. Make it fit a phone screen. Don't run terminal commands. Don't change anything outside this folder.
```

### undo-test-prompt.txt
```
Make the background bright green.
```

### index.html
```
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Test Bakery</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <header>
    <h1>Test Bakery</h1>
    <p class="tagline">Fresh bread and cakes, baked every morning.</p>
  </header>
  <main>
    <section id="menu">
      <h2>Menu</h2>
      <ul class="menu">
        <li><span>Sourdough loaf</span><span>$6.00</span></li>
        <li><span>Cinnamon roll</span><span>$3.50</span></li>
        <li><span>Lemon cake slice</span><span>$4.25</span></li>
      </ul>
    </section>
    <section id="hours">
      <h2>Opening hours</h2>
      <p>Monday to Friday: 7am to 6pm</p>
      <p>Saturday: 8am to 4pm</p>
      <p>Sunday: closed</p>
    </section>
    <section id="contact">
      <h2>Contact</h2>
      <p>12 Example Street</p>
      <p>test@example.com</p>
    </section>
  </main>
  <footer>
    <p>Test Bakery is a made-up business for a tutorial.</p>
  </footer>
</body>
</html>
```

### style.css
```
/* Test Bakery: one plain style file, no web fonts, nothing loaded from the internet. */
body {
  margin: 0;
  background: #fff8ee;
  color: #3b2a1a;
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  line-height: 1.6;
}

header {
  background: #c8553d;
  color: #fff8ee;
  text-align: center;
  padding: 2.5em 1em 2em;
}

header h1 {
  margin: 0;
  font-size: 2.4em;
}

.tagline {
  margin: 0.4em 0 0;
  font-size: 1.1em;
}

main {
  max-width: 40em;
  margin: 0 auto;
  padding: 1em 1.25em 2em;
}

h2 {
  color: #c8553d;
  border-bottom: 2px solid #f0d9b5;
  padding-bottom: 0.2em;
}

.menu {
  list-style: none;
  padding: 0;
  margin: 0;
}

.menu li {
  display: flex;
  justify-content: space-between;
  padding: 0.5em 0;
  border-bottom: 1px dashed #e6cfa8;
}

footer {
  text-align: center;
  font-size: 0.9em;
  color: #7a6450;
  padding: 1.5em 1em 2.5em;
}
```
