/* A2, chapter 10: the four cards of linalool in two orders, and five spots of the maps as threads. A thread that joins two cards side by side
   holds their joint; a thread that would need four bonds or more hangs over the board. The still twin is figs/A2/a2-10-four-cards.py. */
chbFigure("string-board", (function () {
  var CARDS = { A: "CH₂=CH", E: "C(CH₃)(OH)", F: "CH₂-CH₂", C: "CH=C(CH₃)₂" }, ORDER = [["A", "E", "F", "C"], ["A", "F", "E", "C"]];
  // each thread: its words, the cards at its two ends, and its number of bonds in the first and in the second order
  var THREADS = [["c, e", "C", "F", 3, 4, "COSY"], ["i, F", "E", "F", 3, 3, "HMBC"], ["b, E", "A", "E", 3, 5, "HMBC"], ["h, E", "F", "E", 2, 2, "HMBC"],
    ["i, A", "E", "A", 3, 5, "HMBC"]];
  var W = 112, GAP = 21, X0 = 14, Y = 176, HIGH = 46, COSY = "#1D4ED8", HMBC = "#C2410C", WRONG = "#BE123C", RIGHT = "#0F6868", GREY = "#6B7280", INK = "#1a1a1a";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(x, y, x2, y2, hex, wide, more) {
    return "<line " + (more || "") + ' x1="' + x.toFixed(1) + '" y1="' + y.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '" ' + ink("stroke", hex) + "/>";
  }
  function text(x, y, words, hex, side, more) {
    return '<text class="lab" font-size="13" ' + (more || "") + ' text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" ' + ink("fill", hex) + ">" + words + "</text>";
  }
  function dot(x, y, r, hex, full, more) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" stroke-width="1.8" ' + (more || "") + " " + (full ? ink("fill", hex) : 'fill="none" ' + ink("stroke", hex)) + "/>";
  }
  function state(v) {
    var row = ORDER[v.order - 1], held = [0, 0, 0], loose = [];
    THREADS.slice(0, v.threads).forEach(function (t) {
      var a = row.indexOf(t[1]), b = row.indexOf(t[2]);
      if (t[2 + v.order] <= 3 && Math.abs(a - b) === 1) held[Math.min(a, b)]++; else loose.push(t);
    });
    return { row: row, held: held, loose: loose };
  }
  function left(k) { return X0 + k * (W + GAP); }

  return {
    view: "0 0 540 270",
    model: function (v) {
      var s = state(v), n = s.held.filter(function (h) { return h > 0; }).length;
      return { held: n, loose: s.loose.length, say: v.threads === 0 ? "start" : s.loose.length ? "loose" : n === 3 ? "done" : "some" };
    },
    draw: function (v) {
      var out = ['<rect class="bg" x="0" y="0" width="540" height="270"/>'], s = state(v), seen = [0, 0, 0], up = 0;
      s.row.forEach(function (n, k) {
        out.push('<rect x="' + left(k) + '" y="' + Y + '" width="' + W + '" height="' + HIGH + '" rx="4" fill="none" stroke-width="1.4" ' + ink("stroke", GREY) + "/>");
        out.push(text(left(k) + W / 2, Y + HIGH / 2 + 5, CARDS[n], INK, "middle"));
      });
      s.held.forEach(function (h, k) {
        var x = left(k) + W;
        out.push(line(x, Y + HIGH / 2, x + GAP, Y + HIGH / 2, h ? RIGHT : GREY, h ? 4 : 1.6, h ? "" : 'stroke-dasharray="3 3"'));
        out.push(text(x + GAP / 2, Y + HIGH + 24, h ? String(h) : "?", h ? RIGHT : WRONG, "middle", 'font-weight="700"'));
      });
      THREADS.slice(0, v.threads).forEach(function (t) {
        var a = s.row.indexOf(t[1]), b = s.row.indexOf(t[2]), i = Math.min(a, b), j = Math.max(a, b), hex = t[5] === "COSY" ? COSY : HMBC, y, x1, x2;
        if (s.loose.indexOf(t) < 0) {
          y = Y - 16 - 34 * seen[i]; seen[i]++;
        } else {
          y = 74 - 24 * up; up++;
        }
        x1 = left(i) + W / 2 + 12; x2 = left(j) + W / 2 - 12;
        out.push('<path d="M' + x1 + " " + Y + "C" + (x1 + 8) + " " + y + " " + (x2 - 8) + " " + y + " " + x2 + " " + Y + '" fill="none" stroke-width="2.2" ' + (t[5] === "COSY" ? "" : 'stroke-dasharray="6 4" ') + ink("stroke", hex) + "/>");
        y = Y + 0.75 * (y - Y);
        out.push('<rect class="bg" x="' + ((x1 + x2) / 2 - 17) + '" y="' + (y - 10) + '" width="34" height="19"/>');
        out.push(text((x1 + x2) / 2, y + 4, t[0], s.loose.indexOf(t) < 0 ? hex : WRONG, "middle", 'font-weight="700"'));
      });
      return out.join("");
    }
  };
})());
