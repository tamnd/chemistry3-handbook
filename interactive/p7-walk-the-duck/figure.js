/* P7, chapter 10: a point on the voltammogram, and the liquid beside the metal at the same moment. See figure.yaml. */
chbFigure("p7-walk-the-duck", (function () {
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
  /* the error function by its series; good to ten digits for all values used here */
  function erf(x) { var a = x, s = x, k; if (x > 5) return 1; for (k = 1; k < 120 && a > 1e-17 * s; k++) { a = a * 2 * x * x / (2 * k + 1); s += a; } return 2 / Math.sqrt(Math.PI) * Math.exp(-x * x) * s; }
  /* what a stream of 1 that began a time s ago has brought to the place y */
  function far(s, y) { var a; if (s <= 0) return 0; if (y === 0) return 2 * Math.sqrt(s / Math.PI); a = y / (2 * Math.sqrt(s)); return a > 5 ? 0 : 2 * Math.sqrt(s / Math.PI) * Math.exp(-a * a) - y * (1 - erf(a)); }
  function product(k, um) { var y = um * 1e-6 / Math.sqrt(D * STEP / 0.1), s = 0, i, a = far(k * H, y), b; for (i = 0; i < k; i++) { b = far((k - i - 1) * H, y); s += CHI[i] * (a - b); a = b; } return s; }
  function X(e) { return 40 + 184 * (e + 200) / 400; }
  function Y(j) { return 108 - 0.36 * j; }
  function P(um) { return 288 + 168 * um / 150; }
  function Q(s) { return 195 - 150 * s; }
  return {
    view: "0 0 476 250",
    model: function (v) {
      var k = Math.round(N / 4 * v.t);
      return { mv: mv(k), j: unit(0.1, 1) * at(k), metal: 1 - product(k, 0), here: 1 - product(k, v.x), k: k, say: v.t < 1.1 ? "wait" : v.t < 2.1 ? "climb" : v.t < 2.6 ? "peak" : v.t < 4.1 ? "tail" : v.t < 5.6 ? "still" : v.t < 7.1 ? "back" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', a = [], b = [], p = [], k, s, c = unit(0.1, 1);
      [-100, 0, 100, 200].forEach(function (q) { out += '<line class="' + (q ? "grid" : "axis") + '" x1="40" y1="' + Y(q) + '" x2="224" y2="' + Y(q) + '"/>' + text(36, Y(q) + 4, t.num(q, 0), 'text-anchor="end"'); });
      [-200, 0, 200].forEach(function (q) { out += middle(X(q), 212, t.num(q, 0)); });
      for (k = 0; k <= 2 * N; k += 5) a.push([X(mv(k)), Y(c * at(k))]);
      out += path(a, CURVE, 2.4) + '<circle cx="' + f1(X(m.mv)) + '" cy="' + f1(Y(m.j)) + '" r="5" style="' + ink("fill", INK) + '"/>';
      [0, 0.5, 1].forEach(function (q) { out += '<line class="' + (q ? "grid" : "axis") + '" x1="288" y1="' + Q(q) + '" x2="456" y2="' + Q(q) + '"/>' + text(283, Q(q) + 4, t.num(q, 1), 'text-anchor="end"'); });
      [0, 50, 100, 150].forEach(function (q) { out += middle(P(q), 212, t.num(q, 0)); });
      for (k = 0; k <= 50; k++) { s = product(m.k, 3 * k); b.push([P(3 * k), Q(1 - s)]); p.push([P(3 * k), Q(s)]); }
      out += path(p, PRODUCT, 2, 'stroke-dasharray="6 4"') + path(b, PARTNER, 2.6) + path([[P(v.x), 40], [P(v.x), 195]], GREY, 1, 'stroke-dasharray="2 3"') + '<circle cx="' + f1(P(v.x)) + '" cy="' + f1(Q(m.here)) + '" r="4" style="' + ink("fill", PARTNER) + '"/>';
      return out + text(8, 13, vi ? "dòng điện, µA/cm²" : "current, µA/cm²") + text(456, 13, vi ? "nét liền: chất phản ứng" : "solid: partner", 'text-anchor="end"', PARTNER) + text(456, 28, vi ? "nét đứt: sản phẩm" : "dashed: product", 'text-anchor="end"', PRODUCT) +
        text(224, 232, vi ? "điện thế, mV" : "potential, mV", 'text-anchor="end"') + text(456, 232, vi ? "khoảng cách, µm" : "distance, µm", 'text-anchor="end"');
    }
  };
})());
