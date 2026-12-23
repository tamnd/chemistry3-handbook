/* I1, chapter 3: a step that skips species, as a beam with one weight for each electron. See figure.yaml. */
chbFigure("skip-a-step", (function () {
  var W = 440, H = 270, PULL = "#1D4ED8", MARK = "#0F6868";
  var NAME = ["ClO₄⁻", "ClO₃⁻", "HClO₂", "HClO", "Cl₂", "Cl⁻"], Z = [7, 5, 3, 1, 0, -1];
  var HIGH = [9.7424, 7.2906, 4.9765, 1.6296, 0, -1.3601];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function land(v) { return Math.min(5, v.from + 1 + v.skip); }
  function X(e) { return 40 + (e - 1.1) / 0.6 * 360; }
  function S(i) { return 38 + i * 73; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = land(v), n = Z[v.from] - Z[b], s = HIGH[v.from] - HIGH[b];
      return { electrons: n, sum: s, mean: s / n, say: v.from + 1 + v.skip > 5 ? "end" : b === v.from + 1 ? "one" : "skipped" };
    },
    draw: function (v, m, t) {
      var b = land(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, k, y = 205, down = 0;
      for (i = 0; i < 6; i++) {
        var on = i === v.from || i === b, over = i > v.from && i < b;
        if (on) out.push('<rect x="' + (S(i) - 31) + '" y="42" width="62" height="28" rx="5" style="stroke-width:2;fill-opacity:0.14;' + ink("stroke", PULL) + ";" + ink("fill", PULL) + '"/>');
        out.push('<g style="opacity:' + (on ? 1 : over ? 0.75 : 0.4) + '">' + word(S(i), 61, NAME[i], "middle") + "</g>");
      }
      out.push('<path d="M ' + S(v.from) + " 38 Q " + ((S(v.from) + S(b)) / 2) + " " + (24 - 4 * (b - v.from)) + " " + (S(b) - 3) + ' 35" style="fill:none;stroke-width:2.4;' + ink("stroke", PULL) + '"/>');
      out.push('<polygon points="' + S(b) + ",40 " + (S(b) - 10) + ",34 " + (S(b) - 2) + ',28" style="stroke:none;' + ink("fill", PULL) + '"/>');
      out.push('<line x1="24" y1="' + y + '" x2="' + (W - 16) + '" y2="' + y + '" style="stroke:var(--ink, #1a1a1a);stroke-width:4"/>');
      for (i = 11; i <= 17; i++) {
        out.push('<line x1="' + X(i / 10) + '" y1="' + y + '" x2="' + X(i / 10) + '" y2="' + (y + 8) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2"/>');
        out.push(word(X(i / 10), y + 24, t.num(i / 10, 1), "middle", "num"));
      }
      out.push(word(W - 8, y + 42, "V", "end", "num"));
      for (i = v.from; i < b; i++) {
        var n = Z[i] - Z[i + 1], e = (HIGH[i] - HIGH[i + 1]) / n;
        for (k = 0; k < n; k++) out.push('<rect x="' + (X(e) - 11).toFixed(1) + '" y="' + (y - 24 - 23 * k) + '" width="22" height="21" rx="3" style="stroke-width:1.6;fill-opacity:0.3;' + ink("stroke", PULL) + ";" + ink("fill", PULL) + '"/>', word(X(e), y - 9 - 23 * k, "e⁻", "middle", "num"));
        down = y - 31 - 23 * (n - 1) - (i === 3 ? 20 : 0);
        out.push(word(X(e) + (i === 3 ? 8 : 0), down, t.num(e, 3), i === 3 ? "end" : "middle", "num"));
      }
      out.push('<polygon points="' + X(m.mean).toFixed(1) + "," + (y + 3) + " " + (X(m.mean) - 15).toFixed(1) + "," + (y + 55) + " " + (X(m.mean) + 15).toFixed(1) + "," + (y + 55) + '" style="stroke-width:1.5;fill-opacity:0.55;' + ink("stroke", MARK) + ";" + ink("fill", MARK) + '"/>');
      return out.join("");
    }
  };
})());
