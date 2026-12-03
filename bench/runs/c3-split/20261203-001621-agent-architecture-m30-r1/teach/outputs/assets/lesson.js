// Scripts run: let the CSS hide stepper phases and show their controls (without scripts every phase shows).
document.documentElement.classList.add("js");

// Steppers: a worked example that builds up one phase at a time. Earlier phases stay dimmed, the
// current one is highlighted and its caption shown. Play advances every few seconds until the end.
document.querySelectorAll("[data-stepper]").forEach(function (fig) {
  var steps = fig.querySelectorAll("[data-step]");
  var captions = fig.querySelectorAll(".step-captions li");
  var count = fig.querySelector(".step-count");
  var back = fig.querySelector("[data-step-back]");
  var next = fig.querySelector("[data-step-next]");
  var play = fig.querySelector("[data-step-play]");
  var total = Math.max(captions.length, steps.length ? Math.max.apply(null, Array.prototype.map.call(steps, function (s) {
    return parseInt(s.getAttribute("data-step"), 10) || 1;
  })) : 0);
  var current = 1, timer = null;
  function render() {
    steps.forEach(function (s) {
      var n = parseInt(s.getAttribute("data-step"), 10) || 1;
      s.classList.toggle("shown", n < current);
      s.classList.toggle("current", n === current);
    });
    captions.forEach(function (c, i) { c.classList.toggle("current", i + 1 === current); });
    if (count) { count.textContent = "Phase " + current + " of " + total; }
    if (back) { back.disabled = current <= 1; }
    if (next) { next.disabled = current >= total; }
  }
  function stop() { if (timer) { clearInterval(timer); timer = null; if (play) { play.textContent = "Play"; } } }
  if (back) { back.addEventListener("click", function () { stop(); if (current > 1) { current--; render(); } }); }
  if (next) { next.addEventListener("click", function () { stop(); if (current < total) { current++; render(); } }); }
  if (play) {
    play.addEventListener("click", function () {
      if (timer) { stop(); return; }
      if (current >= total) { current = 1; render(); }
      play.textContent = "Pause";
      timer = setInterval(function () {
        if (current >= total) { stop(); return; }
        current++; render();
      }, 2500);
    });
  }
  render();
});

// Practice checks: mark the chosen option and explain it at once.
// A wrong option with data-gap also opens that gap's repair block, so the learner re-reads
// exactly the piece they missed and then retries it.
document.querySelectorAll("[data-check]").forEach(function (box) {
  var buttons = box.querySelectorAll(":scope > .choices button[data-correct]");
  var out = box.querySelector(":scope > .feedback");
  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      buttons.forEach(function (b) { b.classList.remove("right", "wrong"); });
      var right = button.getAttribute("data-correct") === "true";
      button.classList.add(right ? "right" : "wrong");
      var repair = right ? null : document.getElementById(button.getAttribute("data-gap") || "");
      var why = button.getAttribute("data-why") || "";
      if (out) { out.textContent = (right ? "Yes. " : "Not quite. ") + why + (repair ? " The short re-read below fills this gap." : ""); }
      if (repair) {
        repair.open = true;
        repair.classList.add("needed");
        repair.scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    });
  });
});

// Final check: three versions on the same sections. One is shown per visit, rotating through them
// (remembered in localStorage when the browser allows it), and every item's options are shuffled,
// so a retake tests understanding rather than memory of answers or positions.
(function () {
  var forms = Array.prototype.slice.call(document.querySelectorAll("[data-final]"));
  if (!forms.length) { return; }
  var key = "final-check-version:" + location.pathname;
  var start = 0;
  try {
    var last = parseInt(localStorage.getItem(key), 10);
    start = isNaN(last) ? Math.floor(Math.random() * forms.length) : (last + 1) % forms.length;
    localStorage.setItem(key, String(start));
  } catch (e) {
    start = Math.floor(Math.random() * forms.length);
  }
  var taken = 0;

  function shuffle(list) {
    var kids = Array.prototype.slice.call(list.children);
    for (var i = kids.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var tmp = kids[i]; kids[i] = kids[j]; kids[j] = tmp;
    }
    kids.forEach(function (k) { list.appendChild(k); });
  }

  function show(index) {
    var form = forms[index];
    form.hidden = false;
    taken++;
    return form;
  }

  forms.forEach(function (form, index) {
    var items = form.querySelectorAll(".final-item");
    var result = form.querySelector(".final-result");
    var scored = false;
    items.forEach(function (item) {
      var list = item.querySelector(".choices");
      if (list) { shuffle(list); }
      var buttons = item.querySelectorAll("button[data-correct]");
      buttons.forEach(function (button) {
        button.addEventListener("click", function () {
          if (scored) { return; }
          buttons.forEach(function (b) { b.classList.remove("picked"); });
          button.classList.add("picked");
        });
      });
    });

    form.querySelector(".score-final").addEventListener("click", function () {
      if (scored) { return; }
      var unanswered = 0;
      items.forEach(function (item) { if (!item.querySelector("button.picked")) { unanswered++; } });
      result.textContent = "";
      if (unanswered) {
        result.textContent = "Answer all " + items.length + " questions first (" + unanswered + " left).";
        return;
      }
      scored = true;
      var right = 0, reread = {};
      items.forEach(function (item) {
        var picked = item.querySelector("button.picked");
        var ok = picked.getAttribute("data-correct") === "true";
        var correct = item.querySelector('button[data-correct="true"]');
        picked.classList.add(ok ? "right" : "wrong");
        if (correct) { correct.classList.add("right"); }
        var feedback = item.querySelector(".feedback");
        if (feedback) {
          feedback.textContent = ok
            ? "Yes. " + (picked.getAttribute("data-why") || "")
            : "Not quite. " + (picked.getAttribute("data-why") || "") +
              (correct ? " The right answer: " + (correct.getAttribute("data-why") || "") : "");
        }
        if (ok) { right++; return; }
        var id = item.getAttribute("data-section");
        var heading = document.querySelector("#" + id + " h2");
        reread[id] = heading ? heading.firstChild.textContent.trim() : id;
      });

      var share = right / items.length;
      var p = document.createElement("p");
      p.textContent = "You got " + right + " of " + items.length + " (" + Math.round(share * 100) + "%).";
      result.appendChild(p);
      var ids = Object.keys(reread);
      if (ids.length) {
        var intro = document.createElement("p");
        intro.textContent = "Reread these sections:";
        var list = document.createElement("ul");
        ids.forEach(function (id) {
          var li = document.createElement("li");
          var a = document.createElement("a");
          a.href = "#" + id;
          a.textContent = reread[id];
          li.appendChild(a);
          list.appendChild(li);
        });
        result.appendChild(intro);
        result.appendChild(list);
      }
      var pass = parseFloat(form.getAttribute("data-pass") || "0.8");
      var note = document.createElement("p");
      if (share >= pass) {
        note.textContent = "That's a pass: the lesson stuck. The quiz is ready when you are.";
      } else if (taken < forms.length) {
        var next = show((index + 1) % forms.length);
        note.textContent = "Under " + Math.round(pass * 100) + "%: reread the sections above, then take the next version below, which asks different questions.";
        result.appendChild(note);
        next.scrollIntoView({ behavior: "smooth", block: "start" });
        return;
      } else {
        note.textContent = "Still under " + Math.round(pass * 100) + "% after every version: reread those sections, and ask me in the chat about whatever is still unclear.";
      }
      result.appendChild(note);
    });
  });

  show(start);
})();
