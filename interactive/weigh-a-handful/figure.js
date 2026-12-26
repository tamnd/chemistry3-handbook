/* S15, chapter 1: a few grains or many on a scale with steps of 0.1 g, and the band for the number of grains in 1 kg. The words are in
   figure.yaml. The still twin is figs/S15/s15-01-weigh-a-handful.py. */
chbFigure("weigh-a-handful", (function () {
  var W = 400, H = 206, MARK = "#0F6868", RICE = "#A16207", ONE = 0.02, STEP = 0.1, X0 = 172, X1 = 388, MAX = 80000, PAN = 118;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, col) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (col ? " " + ink("fill", col) : "") + '>' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, tint) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="2" fill="' + hex + '" fill-opacity="' + tint + '" stroke-width="1" ' + ink("stroke", hex) + "/>";
  }
  function scale(x, y, w, words) {                            // a pocket scale, the middle of its pan at (x, y)
    return rect(x - w / 2 + 4, y, w - 8, 5, "#6B7280", 0.5) + rect(x - w / 2, y + 5, w, 30, "#6B7280", 0.18) +
      '<rect class="bg" x="' + (x - w / 2 + 10).toFixed(1) + '" y="' + (y + 9).toFixed(1) + '" width="' + (w - 20).toFixed(1) + '" height="22" rx="3"/>' + text("lab", x, y + 24.5, words);
  }
  function X(n) { return X0 + (X1 - X0) * Math.min(n, MAX) / MAX; }
  function grain(k, n) {                                      // the place of grain k of n: rows of a heap, each row one grain shorter
    var row = 0, left = k, wide = 20;
    while (left >= wide) { left -= wide; row += 1; wide = 20 - row; }
    wide = Math.min(wide, n - k + left);                      // the last row may be short, and it stands in the middle
    return [76 + (left - (wide - 1) / 2) * 6.2, PAN - 3 - 5.2 * row];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.grains, shown = Math.round(ONE * n / STEP) / 10, low = Math.round(1000 * n / (shown + STEP / 2));
      return { shown: shown, low: low, high: shown > 0 ? Math.round(1000 * n / (shown - STEP / 2)) : null, say: shown === 0 ? "blind" : n < 50 ? "wide" : "good" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, p, a, b, y = 78;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the heap: at most 200 grains fit in the rows of 20, 19, 18 and so on
      for (i = 0; i < v.grains; i++) {
        p = grain(i, v.grains);
        out.push('<ellipse cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" rx="3.4" ry="1.7" fill="' + RICE + '" fill-opacity="0.35" stroke-width="0.6" ' + ink("stroke", RICE) + "/>");
      }
      out.push(scale(76, PAN, 132, t.num(m.shown, 1) + " g"));
      out.push(text("lab", 76, 178, t.num(v.grains, 0) + (vi ? " hạt" : v.grains === 1 ? " grain" : " grains")));
      for (i = 0; i <= 80000; i += 20000) {
        out.push(line("grid", X(i), 36, X(i), 128) + text("num", X(i), 142, t.num(i / 1000, 0)));
      }
      a = X(m.low);
      b = m.high === null ? X1 : X(m.high);
      out.push(rect(a, y - 12, Math.max(b - a, 1.5), 24, MARK, 0.3));
      if (m.high === null) out.push('<path d="M' + (X1 - 8) + " " + (y - 7) + "L" + (X1 + 2) + " " + y + "L" + (X1 - 8) + " " + (y + 7) + 'Z" ' + ink("fill", MARK) + "/>");
      out.push('<line stroke-width="1.4" stroke-dasharray="4 3" ' + ink("stroke", RICE) + ' x1="' + X(50000).toFixed(1) + '" y1="44" x2="' + X(50000).toFixed(1) + '" y2="128"/>');
      out.push(line("axis", X0, 128, X1, 128));
      out.push(text("lab", (X0 + X1) / 2, 162, vi ? "nghìn hạt trong 1 kg" : "thousand grains in 1 kg"));
      out.push(text("lab", (X0 + X1) / 2, 24, vi ? "số hạt có thể có trong túi" : "the bag can have", "middle", MARK));
      return out.join("");
    },
  };
})());
