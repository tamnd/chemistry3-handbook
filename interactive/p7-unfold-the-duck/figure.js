/* P7, chapter 10: a voltammogram that you pull open, so that its axis becomes the time. See figure.yaml. */
chbFigure("p7-unfold-the-duck", (function () {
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
  function X(k, u) { return k <= N ? 48 + 200 * k / N : 248 + (2 * u - 1) * 200 * (k - N) / N; }
  function Y(j) { return 108 - 0.36 * j; }
  return {
    view: "0 0 476 250",
    model: function (v) {
      var k = Math.round(N / 4 * v.t), j = unit(0.1, 1) * at(k);
      return { mv: mv(k), j: j, k: k, say: v.open < 0.05 ? (v.t < 4 ? "there" : v.t > 4 ? "back" : "turn") : v.open > 0.95 ? "open" : "pull" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', a = [], b = [], k, u = v.open, c = unit(0.1, 1), late;
      [-100, 0, 100, 200].forEach(function (q) { out += '<line class="' + (q ? "grid" : "axis") + '" x1="48" y1="' + Y(q) + '" x2="456" y2="' + Y(q) + '"/>' + text(43, Y(q) + 4, t.num(q, 0), 'text-anchor="end"'); });
      for (k = 0; k <= 2 * N; k += 5) (k <= N ? a : b).push([X(k, u), Y(c * at(k))]);
      b.unshift(a[a.length - 1]);
      out += path([[248, 30], [248, 182]], GREY, 1, 'stroke-dasharray="5 4"') + path(a, CURVE, 2.6) + path(b, PRODUCT, 2.6) + '<circle cx="' + f1(X(m.k, u)) + '" cy="' + f1(Y(m.j)) + '" r="4.5" style="' + ink("fill", INK) + '"/>';
      [0, N / 2, N].forEach(function (q) { out += middle(X(q, u), 202, t.num(mv(q), 0), CURVE) + middle(X(q, u), 220, t.num(4 * q / N, 0), CURVE); });
      late = u > 0.95;
      if (late) [1.5 * N, 2 * N].forEach(function (q) { out += middle(X(q, u) - (q > 1.6 * N ? 8 : 0), 202, t.num(mv(q), 0), PRODUCT) + middle(X(q, u) - (q > 1.6 * N ? 8 : 0), 220, t.num(4 * q / N, 0), PRODUCT); });
      return out + text(8, 202, "mV") + text(8, 220, "s") + text(8, 13, vi ? "mật độ dòng điện, µA/cm²" : "current density, µA/cm²") +
        text(456, 243, late ? (vi ? "thời gian, và điện thế ở lúc đó" : "the time, and the potential then") : (vi ? "điện thế tính từ điểm giữa, và thời gian khi đi" : "potential past the middle, and the time on the way there"), 'text-anchor="end"') +
        text(456, 13, vi ? "đường đi" : "way there", 'text-anchor="end"', CURVE) + text(456, 28, vi ? "đường về" : "way back", 'text-anchor="end"', PRODUCT);
    }
  };
})());
