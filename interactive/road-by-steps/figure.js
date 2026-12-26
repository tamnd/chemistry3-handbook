/* B2, chapter 1: one leap or many steps; see figure.yaml. The enthalpy goes down, and the arrow on the left is the leap of the bomb. */
chbFigure("road-by-steps", (function () {
  var W = 460, H = 240, RED = "#BE123C", DARK = "#1F2937", GREY = "#6B7280", ALL = 2805, X0 = 130, X1 = 446, TOP = 34, LOW = 196;
  var G = [0.3, -0.9, 1.2, -0.4, 0.9, -1.5, 1.0, 0.1, -1.2, 1.4, -0.2, -0.7, 0.6, -1.4, 1.3, 0.4, -1.0, 0.8, -0.5, 1.1, -1.3, 0.5, -0.6, 0.7];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, w, hex, dash) {
    return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + w + '"' +
      (dash ? ' stroke-dasharray="5 4"' : "") + " " + ink("stroke", hex) + "/>";
  }
  function steps(v) {
    var mean = 0, k, out = [];
    for (k = 0; k < v.n; k++) mean += G[k] / v.n;
    for (k = 0; k < v.n; k++) out.push(ALL / v.n * (1 + v.u / 100 * (G[k] - mean)));
    return out;
  }
  function Y(h) { return TOP + h / ALL * (LOW - TOP); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = steps(v), k, sum = 0;
      for (k = 0; k < s.length; k++) sum += s[k];
      return { big: Math.max.apply(null, s), sum: sum, say: v.n < 2 ? "one" : Math.min.apply(null, s) < 0 ? "up" : "down" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = steps(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, h = 0, w = (X1 - X0) / (v.n + 1), x = X0;
      out += line(14, TOP, X1, TOP, 1, GREY, true) + line(14, LOW, X1, LOW, 1, GREY, true);
      out += text(14, TOP - 9, vi ? "glucose và oxygen" : "glucose and oxygen", "start");
      out += text(14, LOW + 32, vi ? "carbon dioxide và nước" : "carbon dioxide and water", "start");
      out += line(44, TOP, 44, LOW - 9, 3, RED) + '<path d="M44 ' + LOW + 'l-5.5 -11h11z" ' + ink("fill", RED) + "/>";
      out += text(54, 118, "2805 kJ", "start");
      for (k = 0; k < v.n; k++) {
        out += line(x, Y(h), x + w, Y(h), 2.4, DARK);
        out += line(x + w, Y(h), x + w, Y(h + s[k]), 2, s[k] < 0 ? RED : GREY);
        h += s[k];
        x += w;
      }
      out += line(x, Y(h), X1, Y(h), 2.4, DARK);
      return out + text(X1, LOW + 32, vi ? "độ cao các bậc là số tự đặt" : "heights of the steps: invented", "end");
    },
  };
})());
