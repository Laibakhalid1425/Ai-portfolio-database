// Mobile nav toggle
document.addEventListener('DOMContentLoaded', function () {
  var toggle = document.querySelector('.nav-toggle');
  var links = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      links.classList.toggle('open');
    });
  }

  // Terminal typing effect (hero, index page only)
  var term = document.getElementById('terminal-body');
  if (term) {
    var raw = term.getAttribute('data-lines');
    var lines = JSON.parse(raw);
    term.textContent = '';

    var textNode = document.createTextNode('');
    var cursor = document.createElement('span');
    cursor.className = 'cursor';
    term.appendChild(textNode);
    term.appendChild(cursor);

    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    if (reduceMotion) {
      textNode.textContent = lines.join('\n');
      return;
    }

    var lineIndex = 0, charIndex = 0, speed = 16;

    function typeNext() {
      if (lineIndex >= lines.length) return;
      var currentLine = lines[lineIndex];
      if (charIndex < currentLine.length) {
        textNode.textContent += currentLine.charAt(charIndex);
        charIndex++;
        setTimeout(typeNext, speed);
      } else {
        lineIndex++;
        charIndex = 0;
        if (lineIndex < lines.length) {
          textNode.textContent += '\n';
        }
        setTimeout(typeNext, 150);
      }
    }
    typeNext();
  }
});
