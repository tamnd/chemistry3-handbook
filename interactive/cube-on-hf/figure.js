/* Q2, chapter 3: a line through two rungs of the ladder of HF energies, and the end that it promises; see figure.yaml. */
chbFigure("cube-on-hf", (function () {
  var RUNGS = [2, 3, 4, 5], PART = [-76.0267709, -76.0571257, -76.0647899, -76.0670452];  /* water by HF in cc-pVDZ to cc-pV5Z, in hartree: data/Q2/water-ladder, ladder.csv */
  var END = -76.0676, DOUBT = 0.0006;                        /* the end from the steps of the ladder, @sec:bas-trust */
  var W = 460, H = 270, X0 = 74, X1 = 440, Y0 = 222, Y1 = 30, LOW = -76.084, HIGH = -76.054, KJ = 2625.4996, GREY = "#4B5563", GREEN = "#15803D", BLUE = "#1D4ED8";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) { return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>"; }
  function py(e) { return Y0 - (Y0 - Y1) * (e - LOW) / (HIGH - LOW); }
  function end(i, p) { var a = Math.pow(RUNGS[i], p), b = Math.pow(RUNGS[i + 1], p); return (b * PART[i + 1] - a * PART[i]) / (b - a); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = Math.round(v.lower) - 2, e = end(i, v.power);
      return { limit: e, miss: (e - END) * KJ, say: e < END - DOUBT ? "low" : e > END + DOUBT ? "high" : "inside" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i = Math.round(v.lower) - 2, p = v.power, x, k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', most = 1.12 * Math.pow(3, -p);
      function px(u) { return X0 + (X1 - X0) * u / most; }
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1 - 4);
      out += '<rect x="' + X0 + '" y="' + py(END + DOUBT).toFixed(1) + '" width="' + (X1 - X0) + '" height="' + (py(END - DOUBT) - py(END + DOUBT)).toFixed(1) + '" fill-opacity="0.35" ' + ink("fill", GREEN) + "/>";
      for (k = -76.08; k < -76.0545; k += 0.005) out += line("tick", X0 - 5, py(k), X0, py(k)) + text("num", X0 - 8, py(k) + 4, t.num(k, 3), "end");
      out += text("num", 6, 14, vi ? "năng lượng HF của nước, Eh" : "HF energy of water, Eh", "start") + text("num", (X0 + X1) / 2, 263, vi ? "1/X mũ " + t.num(p, 1) : "1/X to the power " + t.num(p, 1));
      out += text("num", X0, Y0 + 19, "0");
      x = Math.min(Math.pow(RUNGS[i], -p), most);
      out += line("", px(0), py(m.limit), px(x), py(m.limit + (PART[i] - m.limit) * x * Math.pow(RUNGS[i], p)), ' stroke-width="1.8" ' + ink("stroke", GREY));
      for (k = 1; k < 4; k += 1) {
        x = Math.pow(RUNGS[k], -p);
        out += '<circle cx="' + px(x).toFixed(1) + '" cy="' + py(PART[k]).toFixed(1) + '" r="' + (k === i || k === i + 1 ? 5 : 3.5) + '" fill="var(--bg, #ffffff)" stroke-width="1.8" ' + ink("stroke", GREY) + "/>";
        out += line("tick", px(x), Y0, px(x), Y0 + 5);
        if (k < 3 || px(x) - X0 > 14) out += text("num", px(x), Y0 + (k === 3 ? 33 : 19), "DTQ5".charAt(k));
      }
      out += '<rect x="' + (X0 - 5) + '" y="' + (py(m.limit) - 5).toFixed(1) + '" width="10" height="10" fill="var(--bg, #ffffff)" stroke-width="2" ' + ink("stroke", BLUE) + "/>";
      out += text("num", 436, 214, (vi ? "ước lượng: " : "estimate: ") + t.num(m.limit, 4) + " Eh", "end");
      return out;
    },
  };
})());
