/* Q2, chapter 3: a line through two rungs of the ladder, and the estimate of its end; see figure.yaml. */
chbFigure("two-rungs-one-limit", (function () {
  var RUNGS = [2, 3, 4, 5], PART = [];                       /* what MP2 adds for water in cc-pVDZ to cc-pV5Z, in hartree: data/Q2/set-trials, rungs.csv */
  var W = 460, H = 270, X0 = 62, X1 = 440, Y0 = 222, Y1 = 30, LOW = -0.31, HIGH = -0.195, KJ = 2625.4996, RED = "#BE123C", BLUE = "#1D4ED8";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) { return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>"; }
  function py(e) { return Y0 - (Y0 - Y1) * (e - LOW) / (HIGH - LOW); }
  function end(i, p) { var a = Math.pow(RUNGS[i], p), b = Math.pow(RUNGS[i + 1], p); return (b * PART[i + 1] - a * PART[i]) / (b - a); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = Math.round(v.lower) - 2, e = end(i, v.power);
      return { limit: e, gap: (PART[i + 1] - e) * KJ, say: v.power !== 3 ? "power" : i === 0 ? "small" : i === 1 ? "middle" : "best" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i = Math.round(v.lower) - 2, p = v.power, x, k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', most = 1.06 * Math.pow(2, -p);
      function px(u) { return X0 + (X1 - X0) * u / most; }
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1 - 4);
      for (k = -0.3; k < -0.195; k += 0.02) out += line("tick", X0 - 5, py(k), X0, py(k)) + text("num", X0 - 8, py(k) + 4, t.num(k, 2), "end");
      out += text("num", 6, 14, vi ? "phần thêm của MP2, Eh" : "what MP2 adds, Eh", "start") + text("num", (X0 + X1) / 2, 263, vi ? "1/X mũ " + t.num(p, 1) : "1/X to the power " + t.num(p, 1));
      out += text("num", X0, Y0 + 19, "0");
      x = Math.pow(RUNGS[i], -p);
      out += line("", px(0), py(m.limit), px(x), py(PART[i]), ' stroke-width="1.8" ' + ink("stroke", RED));
      for (k = 0; k < 4; k += 1) {
        x = Math.pow(RUNGS[k], -p);
        out += '<circle cx="' + px(x).toFixed(1) + '" cy="' + py(PART[k]).toFixed(1) + '" r="' + (k === i || k === i + 1 ? 5 : 3.5) + '" fill="var(--bg, #ffffff)" stroke-width="1.8" ' + ink("stroke", RED) + "/>";
        out += line("tick", px(x), Y0, px(x), Y0 + 5);
        if (k < 3 || px(x) - X0 > 14) out += text("num", px(x), Y0 + (k === 3 ? 33 : 19), "DTQ5".charAt(k));
      }
      out += '<rect x="' + (X0 - 5) + '" y="' + (py(m.limit) - 5).toFixed(1) + '" width="10" height="10" fill="var(--bg, #ffffff)" stroke-width="2" ' + ink("stroke", BLUE) + "/>";
      out += text("num", 436, 196, (vi ? "ước lượng: " : "estimate: ") + t.num(m.limit, 4) + " Eh", "end");
      return out;
    },
  };
})());
