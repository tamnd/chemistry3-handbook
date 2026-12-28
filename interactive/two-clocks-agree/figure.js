/* E4, chapter 7: the ages that the two uranium clocks of one zircon show, for a true age and a loss of lead today that the reader chooses.
   Half-lives from data/E4/uranium-and-rubidium. The still twin is in figs/E4/e4-07-clocks.py. */
chbFigure("two-clocks-agree", (function () {
  var W = 430, H = 290, X0 = 44, X1 = 264, Y0 = 246, Y1 = 26;
  var K8 = Math.LN2 / 4.468, K5 = Math.LN2 / 0.704, SLOW = "#6D28D9", FAST = "#EA580C";
  var BG = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + ink("stroke", hex) + "/>";
  }
  function dot(x, y, r, hex) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function px(t) { return X0 + (X1 - X0) * t / 4.5; }
  function py(t) { return Y0 + (Y1 - Y0) * t / 4.5; }
  function show(t, loss, k) { return Math.log(1 + (1 - loss / 100) * (Math.exp(k * t) - 1)) / k; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = show(v.t, v.loss, K8), b = show(v.t, v.loss, K5);
      return { slow: a, fast: b, gap: b - a, say: v.loss === 0 ? "closed" : v.t < 0.5 ? "young" : v.loss < 10 ? "little" : "lost" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], k, d8 = [], d5 = [];
      [0, 1, 2, 3, 4].forEach(function (g) {
        out.push(line(X0, py(g), X1, py(g), "#9CA3AF", 0.4), text("num", X0 - 6, py(g) + 4, t.num(g, 0), "end"));
        out.push(line(px(g), Y0, px(g), Y0 + 4, "#1a1a1a", 1), text("num", px(g), Y0 + 17, t.num(g, 0)));
      });
      out.push(line(X0, Y0, X0, Y1 - 6, "#1a1a1a", 1), line(X0, Y0, X1, Y0, "#1a1a1a", 1));
      out.push(text("lab", X0 + 4, 13, vi ? "tuổi mà đồng hồ chỉ, Ga" : "age that a clock shows, Ga", "start"), text("lab", (X0 + X1) / 2, Y0 + 35, vi ? "tuổi thật, Ga" : "true age, Ga"));
      out.push(line(px(0), py(0), px(4.5), py(4.5), "#1a1a1a", 1.2));
      for (k = 0; k <= 45; k++) {
        d8.push((k ? "L" : "M") + f1(px(k / 10)) + "," + f1(py(show(k / 10, v.loss, K8))));
        d5.push((k ? "L" : "M") + f1(px(k / 10)) + "," + f1(py(show(k / 10, v.loss, K5))));
      }
      if (v.loss > 0) out.push('<path fill="none" stroke-width="1.8" d="' + d8.join(" ") + '" ' + ink("stroke", SLOW) + "/>", '<path fill="none" stroke-width="1.8" stroke-dasharray="5 3" d="' + d5.join(" ") + '" ' + ink("stroke", FAST) + "/>");
      out.push(line(px(v.t), Y0, px(v.t), py(v.t), "#6B7280", 0.9, "2 3"), dot(px(v.t), py(v.t), 3.5, "#1a1a1a"), dot(px(v.t), py(m.fast), 5, FAST), dot(px(v.t), py(m.slow), 3.8, SLOW));
      out.push(text("lab", 282, 60, vi ? "tuổi thật" : "true age", "start"), text("num", 282, 78, t.num(v.t, 1) + " Ga", "start"));
      out.push(text("lab", 282, 116, "²³⁵U → ²⁰⁷Pb", "start", FAST), text("num", 282, 134, t.num(m.fast, 2) + " Ga", "start"));
      out.push(text("lab", 282, 172, "²³⁸U → ²⁰⁶Pb", "start", SLOW), text("num", 282, 190, t.num(m.slow, 2) + " Ga", "start"));
      return out.join("");
    },
  };
})());
