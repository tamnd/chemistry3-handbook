/* F5, chapter 13: a history of ten steps, one of them changed a number, and the reader chooses four places to look. After each look the
   steps that are out of the question turn grey. The rule is the one of the text: a good step takes itself and all before it away, a bad
   one all behind it. The still twin is figs/F5/f5-13-history.py. */
chbFigure("find-the-day", (function () {
  var W = 440, H = 244, GOOD = "#0F6868", BAD = "#BE123C", OPEN = "#1D4ED8";

  function walk(v) {
    var first = 1, last = 10, rows = [], wasted = false;
    [v.a, v.b, v.c, v.d].forEach(function (at) {
      if (first === last) return;
      var good = at < v.bad, f = good ? Math.max(first, at + 1) : first, l = good ? last : Math.min(last, at);
      if (f === first && l === last) wasted = true;
      rows.push({ at: at, good: good, first: first, last: last });
      first = f;
      last = l;
    });
    return { rows: rows, first: first, last: last, wasted: wasted };
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = walk(v), left = w.last - w.first + 1;
      return { left: left, looks: w.rows.length, first: w.first, last: w.last, say: left === 1 ? "found" : w.wasted ? "wasted" : "more" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", w = walk(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function words(x, y, s, color) { out.push('<text class="lab" x="' + x + '" y="' + y + '" text-anchor="start"' + (color ? " " + ink("fill", color) : "") + ">" + s + "</text>"); }
      function x(k) { return 60 + 29 * k; }
      function row(y, first, last, look) {
        out.push('<path d="M' + x(1) + " " + y + "H" + x(10) + '" stroke="currentColor" stroke-opacity="0.45" stroke-width="1.4"/>');
        for (var k = 1; k <= 10; k++) {
          var on = k >= first && k <= last;
          out.push('<circle cx="' + x(k) + '" cy="' + y + '" r="10.5" style="fill:var(--paper, #fff)"/><circle cx="' + x(k) + '" cy="' + y + '" r="10.5" fill="' + (on ? OPEN : "#6B7280") + '" fill-opacity="' + (on ? 0.25 : 0.12) +
            '" stroke-width="1.6" ' + ink("stroke", on ? OPEN : "#6B7280") + (on ? "" : ' stroke-dasharray="3 2.5"') + '/><text x="' + x(k) + '" y="' + (y + 4) + '" font-size="11.5" text-anchor="middle" fill="currentColor"' +
            (on ? "" : ' fill-opacity="0.6"') + ">" + k + "</text>");
        }
        if (look) {
          var c = look.good ? GOOD : BAD;
          out.push('<circle cx="' + x(look.at) + '" cy="' + y + '" r="14.5" fill="none" stroke-width="2.6" ' + ink("stroke", c) + "/>");
          words(372, y + 4, look.good ? (vi ? "918, tốt" : "918, good") : (vi ? "838, hỏng" : "838, bad"), c);
        }
      }
      w.rows.forEach(function (r, i) { words(8, 28 + 44 * i, (vi ? "lần " : "look ") + (i + 1)); row(24 + 44 * i, r.first, r.last, r); });
      words(8, 28 + 44 * w.rows.length, vi ? "còn lại" : "left");
      row(24 + 44 * w.rows.length, w.first, w.last, null);
      return out.join("");
    },
  };
})());
