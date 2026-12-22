/* F3, chapter 10: eight readings in a heap, a ninth at 5.0, and a tenth that you move. The grey zone is the test of Grubbs for ten
   readings at 5 percent. All readings are made up. The colours are those of the chapter (figs/F3/_f3_10.py), mixed with the
   ink of the page so that they are light on a dark page. */
chbFigure("one-hides-another", (function () {
  var W = 400, H = 170, READ = "#4C7391", FAR = "#B3471B", NINE = [3.0, 3.1, 3.2, 3.2, 3.3, 3.3, 3.4, 3.5, 5.0], LIMIT = 2.290;
  var X0 = 14, X1 = 386, Y = 128, TOP = 44, R = 5;

  function X(v) { return X0 + (X1 - X0) * (v - 1) / 7.5; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function round(v, k) { return Math.round(v * k) / k; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = NINE.concat([v.x]), sum = 0, sq = 0, far = 0, mean, s, g;
      all.forEach(function (r) { sum += r; });
      mean = sum / 10;
      all.forEach(function (r) { sq += (r - mean) * (r - mean); far = Math.max(far, Math.abs(r - mean)); });
      s = Math.sqrt(sq / 9);
      g = far / s;
      return { mean: round(mean, 100), s: round(s, 1000), g: round(g, 100), low: mean - LIMIT * s, high: mean + LIMIT * s,
        say: g <= LIMIT ? "hidden" : v.x <= 5 ? "one" : "other" };
    },
    draw: function (v, m, t) {
      var out = [], k, vi = t.lang === "vi", done = [], left = Math.max(X(m.low), X0), right = Math.min(X(m.high), X1);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect class="ground" x="' + t.f2(left) + '" y="' + TOP + '" width="' + t.f2(right - left) + '" height="' + (Y - TOP) + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y + '" x2="' + X1 + '" y2="' + Y + '"/>');
      for (k = 1; k <= 8; k++) {
        out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="' + Y + '" x2="' + t.f2(X(k)) + '" y2="' + (Y + 5) + '"/>');
        out.push(text("num", X(k), Y + 20, t.num(k, 0)));
      }
      out.push('<line class="ref" x1="' + t.f2(X(m.mean)) + '" y1="' + Y + '" x2="' + t.f2(X(m.mean)) + '" y2="' + TOP + '"/>');
      out.push(text("lab", X(m.mean), TOP - 7, (vi ? "trung bình " : "mean ") + t.num(m.mean, 2)));
      out.push(text("lab", right, TOP - 24, (vi ? "giới hạn " : "limit ") + t.num(m.high, 2)));
      out.push('<line class="tick" x1="' + t.f2(right) + '" y1="' + (TOP - 19) + '" x2="' + t.f2(right) + '" y2="' + TOP + '"/>');
      NINE.concat([v.x]).forEach(function (r, i) {
        var level = 0, cx = X(r), beyond = r > m.high;
        while (done.some(function (q) { return q[1] === level && Math.abs(q[0] - cx) < 1.7 * R; })) level++;
        done.push([cx, level]);
        out.push('<circle cx="' + t.f2(cx) + '" cy="' + t.f2(Y - R - 1 - level * 2 * R) + '" r="' + R + '" style="' + ink("fill", beyond ? FAR : READ) + '"/>');
        if (i === 9) out.push('<circle cx="' + t.f2(cx) + '" cy="' + t.f2(Y - R - 1 - level * 2 * R) + '" r="' + (R + 3) + '" fill="none" stroke-width="1.2" style="' + ink("stroke", FAR) + '"/>');
      });
      return out.join("");
    },
  };
})());
