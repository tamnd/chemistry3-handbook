/* F1, chapter 7: the chain with two half-lives that the reader chooses, against the six readings of the brass rod from Rutherford's book of 1905
   (data/F1/rutherford-1905). Left the map of all pairs, right the curve. The still twin is figs/F1/f1-07-fit-valley.py. */
chbFigure("two-half-lives", (function () {
  var W = 440, H = 270, X0 = 40, Y0 = 216, S = 160, GX = 252, GW = 172, LOW = 20, HIGH = 1000, CB = "#B3471B", CF = "#5B3E8F";
  var T = [15, 30, 60, 120, 220, 305], R = [0.23, 0.37, 0.63, 0.91, 1.0, 0.96], N = 80, map = null;
  function top(p, q) { return Math.abs(p / q - 1) < 1e-9 ? 1 / p : Math.log(q / p) / (q - p); }
  function amount(t, p, q) { return Math.abs(p / q - 1) < 1e-9 ? p * t * Math.exp(-p * t) : p * (Math.exp(-p * t) - Math.exp(-q * t)) / (q - p); }
  function share(t, p, q) { return amount(t, p, q) / amount(top(p, q), p, q); }
  function misfit(one, two) {
    var p = Math.LN2 / one, q = Math.LN2 / two, s = 0, i, d;
    for (i = 0; i < T.length; i++) { d = R[i] - share(T[i], p, q); s += d * d; }
    return 100 * Math.sqrt(s / T.length);
  }
  function place(h) { return S * Math.log(h / LOW) / Math.log(HIGH / LOW); }
  function X(t) { return GX + GW * t / 360; }
  function Y(y) { return Y0 - 145 * y; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(more, x1, y1, x2, y2) {
    return "<line " + more + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>';
  }
  /* The map does not depend on the sliders: squares with a misfit below 5 percent, and the darker ones below 2 percent. */
  function squares() {
    var light = "", dark = "", a = S / N, i, j, m, d;
    for (i = 0; i < N; i++) for (j = 0; j < N; j++) {
      m = misfit(LOW * Math.pow(HIGH / LOW, (i + 0.5) / N), LOW * Math.pow(HIGH / LOW, (j + 0.5) / N));
      d = "M" + (X0 + i * a).toFixed(1) + " " + (Y0 - j * a).toFixed(1) + "h" + a + "v-" + a + "h-" + a + "z";
      if (m < 2) dark += d; else if (m < 5) light += d;
    }
    return "<path " + ink("fill", CF) + ' fill-opacity="0.25" d="' + light + '"/><path ' + ink("fill", CF) + ' fill-opacity="0.65" d="' + dark + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = misfit(v.one, v.two), t = top(Math.LN2 / v.one, Math.LN2 / v.two);
      return { misfit: m, top: t, say: m < 2 ? (v.one > v.two ? "slow" : "fast") : m < 5 ? "band" : t < 220 ? "early" : "late" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", d = [], i;
      var p = Math.LN2 / v.one, q = Math.LN2 / v.two, x = X0 + place(v.one), y = Y0 - place(v.two), marks = [30, 100, 300, 1000];
      if (map === null) map = squares();
      out.push(map);
      for (i = 0; i < marks.length; i++) {
        out.push(line('class="grid"', X0 + place(marks[i]), Y0, X0 + place(marks[i]), Y0 - S), line('class="grid"', X0, Y0 - place(marks[i]), X0 + S, Y0 - place(marks[i])));
        out.push(text("num", X0 + place(marks[i]), Y0 + 16, t.num(marks[i], 0)), text("num", X0 - 6, Y0 - place(marks[i]) + 3.5, t.num(marks[i], 0), "end"));
      }
      out.push(line('class="axis"', X0, Y0, X0 + S + 4, Y0), line('class="axis"', X0, Y0, X0, Y0 - S - 4));
      out.push(text("lab", X0 + S / 2, Y0 + 36, vi ? "bước đầu, phút" : "first step, min"), text("lab", X0 - 30, Y0 - S - 14, vi ? "bước sau, phút" : "second step, min", "start"));
      out.push(line('stroke-width="1.6" ' + ink("stroke", CB), x - 9, y, x + 9, y), line('stroke-width="1.6" ' + ink("stroke", CB), x, y - 9, x, y + 9));
      for (i = 0; i <= 360; i += 120) out.push(line('class="grid"', X(i), Y0, X(i), Y(1)), text("num", X(i), Y0 + 16, i));
      for (i = 0; i <= 2; i++) out.push(line('class="grid"', GX, Y(i / 2), X(360), Y(i / 2)), text("num", GX - 6, Y(i / 2) + 3.5, i === 1 ? t.num(0.5, 1) : i / 2, "end"));
      out.push(line('class="axis"', GX, Y0, X(360) + 4, Y0), line('class="axis"', GX, Y0, GX, Y0 - S - 4));
      out.push(text("lab", X(180), Y0 + 36, vi ? "thời gian, phút" : "time, min"), text("lab", GX - 16, Y0 - S - 14, vi ? "độ phóng xạ" : "activity", "start"));
      for (i = 0; i <= 120; i++) d.push((i ? "L" : "M") + X(3 * i).toFixed(1) + " " + Y(share(3 * i, p, q)).toFixed(1));
      out.push('<path fill="none" stroke-width="2.4" ' + ink("stroke", CB) + ' d="' + d.join("") + '"/>');
      for (i = 0; i < T.length; i++) out.push('<circle r="4" fill="currentColor" cx="' + X(T[i]).toFixed(1) + '" cy="' + Y(R[i]).toFixed(1) + '"/>');
      return out.join("");
    },
  };
})());
