/* P7, chapter 10: one voltammogram for a scan speed and a concentration that you choose. See figure.yaml. */
chbFigure("p7-change-the-speed", (function () {
  var GREY = "#6B7280", INK = "#111827", CURVE = "#0F6868", PARTNER = "#86198F", PRODUCT = "#B45309", F = 96485.33212, D = 7e-10, STEP = 8.314462618 * 298.15 / 96485.33212, N = 400;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function middle(x, y, words, hex) { return text(x, y, words, 'text-anchor="middle"', hex); }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function box(x, y, w, h, hex, full) { return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(0, h)) + '" fill="' + (full ? hex : "none") + '" fill-opacity="0.75" stroke-width="1.4" style="' + ink("stroke", hex) + '"/>'; }
  /* the scan of 200 mV past the middle and back in 2 N equal steps: the stream chi at the middle of each step, from the balance at the metal at its end */
  var H = 0.4 / STEP / N, CHI = (function () {
    var w = [], out = [], i, k, e, gone, root = Math.sqrt(Math.PI);
    for (k = 1; k <= 2 * N; k++) w.push(2 * (Math.sqrt(k * H) - Math.sqrt((k - 1) * H)) / root);
    for (i = 0; i < 2 * N; i++) {
      gone = 0; for (k = 0; k < i; k++) gone += out[k] * w[i - k];
      e = Math.exp((i < N ? -N / 2 + i + 1 : 1.5 * N - i - 1) * H);
      out.push((e * (1 - gone) - gone) / ((1 + e) * w[0]));
    }
    return out;
  }());
  function unit(speed, c) { return 100 * F * c * Math.sqrt(D * speed / STEP); }   /* µA/cm^2 */
  function mv(k) { return (k <= N ? -200 + 400 * k / N : 600 - 400 * k / N) || 0; }   /* after k steps */
  function at(k) { return k < 1 ? CHI[0] : k > 2 * N - 1 ? CHI[2 * N - 1] : (CHI[k - 1] + CHI[k]) / 2; }
  /* the peak through the largest (or lowest) step and its two neighbours: [mV, height in units] */
  function top(sign) {
    var i = 1, k, p, q, r, s, x; for (k = 1; k < 2 * N - 1; k++) if (sign * CHI[k] > sign * CHI[i]) i = k;
    p = CHI[i - 1]; q = CHI[i]; r = CHI[i + 1]; s = (p - r) / (2 * (p - 2 * q + r)); x = i < N ? -N / 2 + i + 0.5 + s : 1.5 * N - i - 0.5 - s;
    return [1000 * STEP * H * x, q - (p - r) * s / 4];
  }
  var UP = top(1), LOW = top(-1);
  function X(e) { return 48 + 408 * (e + 200) / 400; }
  function Y(j) { return 134 - 0.056 * j; }
  return {
    view: "0 0 476 250",
    model: function (v) {
      var u = unit(v.v, v.c), s = 1 / (1 + Math.exp(-UP[0] / 1000 / STEP)), plain = Math.abs(v.v - 0.1) < 1e-6, one = Math.abs(v.c - 1) < 1e-6;
      return { j: u * UP[1], wide: UP[0] - LOW[0], part: u * UP[1] / v.c / Math.sqrt(v.v), len: 1e8 * F * D * v.c * s / (u * UP[1]), say: plain ? (one ? "first" : "more") : (one ? "fast" : "both") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', a = [], b = [], k, u = unit(v.v, v.c), w = unit(0.1, 1);
      [-1000, 0, 1000].forEach(function (q) { out += '<line class="' + (q ? "grid" : "axis") + '" x1="48" y1="' + Y(q) + '" x2="456" y2="' + Y(q) + '"/>' + text(43, Y(q) + 4, t.num(q / 1000, 0), 'text-anchor="end"'); });
      [-200, -100, 0, 100, 200].forEach(function (q) { out += middle(X(q), 225, t.num(q, 0)); });
      [UP, LOW].forEach(function (q) { out += path([[X(q[0]), 26], [X(q[0]), 210]], GREY, 1.2, 'stroke-dasharray="5 4"'); });
      for (k = 0; k <= 2 * N; k += 5) { a.push([X(mv(k)), Y(u * at(k))]); b.push([X(mv(k)), Y(w * at(k))]); }
      out += path(b, GREY, 1.6, 'stroke-dasharray="3 3"') + path(a, CURVE, 2.6);
      [UP, LOW].forEach(function (q) { out += '<circle cx="' + f1(X(q[0])) + '" cy="' + f1(Y(u * q[1])) + '" r="4.5" style="' + ink("fill", INK) + '"/>'; });
      return out + text(8, 13, vi ? "mật độ dòng điện, mA/cm²" : "current density, mA/cm²") + text(456, 243, vi ? "điện thế tính từ điểm giữa, mV" : "potential past the middle, mV", 'text-anchor="end"') + text(456, 13, vi ? "nét đứt mờ: 0,1 V/s, 1 mmol/L" : "faint, dashed: 0.1 V/s, 1 mmol/L", 'text-anchor="end"', GREY);
    }
  };
})());
