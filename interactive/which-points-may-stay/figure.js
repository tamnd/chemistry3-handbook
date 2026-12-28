/* P8, chapter 6: which points may stay. The silica in its straight form, two ends to move, and what the line says; see figure.yaml.
   The still picture is figs/P8/p8-06-plots.py (choose). X, N are data/P8/nitrogen-on-silica, adsorption, up to x = 0.72. */
chbFigure("which-points-may-stay", (function () {
  var W = 420, H = 270, X0 = 44, X1 = 262, Y0 = 226, Y1 = 28, XM = 0.6, YM = 0.32, SEAT = "#15803D", PUSH = "#C2410C";
  var X = [0.00047, 0.01141, 0.02896, 0.04842, 0.06856, 0.08917, 0.11026, 0.13136, 0.15341, 0.17548, 0.19822, 0.23884, 0.28711, 0.33645, 0.38293, 0.43054, 0.47864, 0.52652, 0.57401, 0.62164, 0.66888, 0.7165];
  var N = [0.3717, 0.8213, 1.0776, 1.2848, 1.4659, 1.6313, 1.7842, 1.9269, 2.0628, 2.1972, 2.3246, 2.5392, 2.778, 3.0133, 3.2297, 3.4533, 3.689, 3.9374, 4.2099, 4.516, 4.8749, 5.312];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function px(x) { return X0 + (X1 - X0) * x / XM; }
  function py(y) { return Y0 - (Y0 - Y1) * y / YM; }
  function straight(i) { return X[i] / (N[i] * (1 - X[i])); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.a, b = v.a + v.w, i, k = [], sx = 0, sy = 0, xx = 0, xy = 0, yy = 0, q;
      for (i = 0; i < X.length; i += 1) if (X[i] >= a - 1e-9 && X[i] <= b + 1e-9) k.push(i);
      q = k.length;
      k.forEach(function (j) { sx += X[j]; sy += straight(j); });
      k.forEach(function (j) { var u = X[j] - sx / q, w = straight(j) - sy / q; xx += u * u; xy += u * w; yy += w * w; });
      var slope = xy / xx, cut = sy / q - slope * sx / q, layer = 1 / (slope + cut), c = 1 + slope / cut;
      var grows = 1, inside = 0, near = 0, read = 0, want;
      for (i = 1; i < q; i += 1) if (N[k[i]] * (1 - X[k[i]]) <= N[k[i - 1]] * (1 - X[k[i - 1]])) grows = 0;
      if (c > 0) {
        inside = N[k[0]] < layer && layer < N[k[q - 1]] ? 1 : 0;
        for (i = 1; i < X.length; i += 1) if (N[i] >= layer) { read = X[i - 1] + (layer - N[i - 1]) / (N[i] - N[i - 1]) * (X[i] - X[i - 1]); break; }
        want = 1 / (1 + Math.sqrt(c));
        near = Math.abs(read - want) <= 0.2 * want ? 1 : 0;
      }
      var plus = c > 0 ? 1 : 0, kept = grows + plus + inside + near;
      return { b: b, q: q, first: k[0], last: k[q - 1], slope: slope, cut: cut, c: c, area: layer * 97.558680312, r2: xy * xy / (xx * yy), grows: grows, plus: plus, inside: inside, near: near, kept: kept,
        say: q < 3 ? "two" : c <= 0 ? "minus" : kept === 4 ? "all" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, end;
      out.push(text("lab", 6, 14, "x/[n(1 − x)], g/mmol", "start"));
      out.push('<rect x="' + px(v.a).toFixed(1) + '" y="' + Y1 + '" width="' + (px(Math.min(XM, m.b)) - px(v.a)).toFixed(1) + '" height="' + (Y0 - Y1) + '" fill-opacity="0.12" ' + ink("fill", SEAT) + "/>");
      [0, 0.1, 0.2, 0.3].forEach(function (q) {
        out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + py(q).toFixed(1) + '" y2="' + py(q).toFixed(1) + '"/>');
        out.push(text("num", X0 - 6, py(q) + 4, t.num(q, 1), "end"));
      });
      [0, 0.2, 0.4, 0.6].forEach(function (q) { out.push(text("num", px(q), Y0 + 15, t.num(q, 1))); });
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/>', '<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      out.push(text("lab", (X0 + X1) / 2, Y0 + 33, vi ? "áp suất tương đối x" : "relative pressure x"));
      // the line, drawn as far as it stays in the picture
      var from = m.cut < 0 ? -m.cut / m.slope : 0;
      end = Math.min(XM, (YM - m.cut) / m.slope);
      out.push('<path fill="none" stroke-width="2" ' + ink("stroke", m.kept === 4 ? SEAT : PUSH) + (m.kept === 4 ? "" : ' stroke-dasharray="6 4"') + ' d="M' + px(from).toFixed(1) + " " + py(m.cut + m.slope * from).toFixed(1) + "L" + px(end).toFixed(1) + " " + py(m.cut + m.slope * end).toFixed(1) + '"/>');
      for (i = 0; i < X.length; i += 1) if (X[i] < XM && straight(i) < YM) {
        var used = i >= m.first && i <= m.last;
        out.push('<circle r="3.2" stroke-width="1.4" ' + (used ? ink("fill", SEAT) : 'fill="none" stroke="' + SEAT + '"') + ' cx="' + px(X[i]).toFixed(1) + '" cy="' + py(straight(i)).toFixed(1) + '"/>');
      }
      // the four rules
      var names = vi ? ["n(1 − x) tăng", "C dương", "lớp trong cửa sổ", "x của lớp hợp C"] : ["n(1 − x) grows", "C is positive", "layer in window", "x of layer fits C"];
      out.push(text("lab", 278, 14, vi ? "bốn quy tắc" : "the four rules", "start"));
      [m.grows, m.plus, m.inside, m.near].forEach(function (ok, j) {
        var row = 48 + 46 * j, hex = ok ? SEAT : PUSH;
        out.push(text("lab", 278, row, (j + 1) + ". " + names[j], "start"));
        out.push('<path fill="none" stroke-width="2" ' + ink("stroke", hex) + ' d="' + (ok ? "M280 " + (row + 13) + "l4 5l8 -10" : "M280 " + (row + 8) + "l10 10m0 -10l-10 10") + '"/>');
        out.push(text("lab", 298, row + 18, ok ? (vi ? "giữ đúng" : "kept") : (vi ? "phạm" : "broken"), "start"));
      });
      return out.join("");
    },
  };
})());
