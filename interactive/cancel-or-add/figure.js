/* Q2, chapter 12: pairs of errors with a chosen correlation, and the spread of their difference. See figure.yaml.
   The still twin is figs/Q2/q2-12-cancel-or-add.py. */
chbFigure("cancel-or-add", (function () {
  var W = 440, H = 262, S = 1.55, CX = 112, CY = 128, BX = 330, N = 200;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, paint, more) {
    return "<line " + paint + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (more || "") + "/>";
  }
  // two columns of N numbers with mean 0, standard deviation 1 and correlation 0
  var base = null;
  function normals() {
    if (base) return base;
    var state = 2014, a = [], b = [], i, u, w;
    function die() { state = state * 16807 % 2147483647; return state / 2147483647; }
    for (i = 0; i < N; i++) {
      u = Math.sqrt(-2 * Math.log(die())); w = 2 * Math.PI * die();
      a.push(u * Math.cos(w)); b.push(u * Math.sin(w));
    }
    function dot(p, q) { return p.reduce(function (s, x, k) { return s + x * q[k]; }, 0) / N; }
    function clean(p) {
      var m = p.reduce(function (s, x) { return s + x; }, 0) / N, z = p.map(function (x) { return x - m; }), l = Math.sqrt(dot(z, z));
      return z.map(function (x) { return x / l; });
    }
    a = clean(a); b = clean(b);
    var c = dot(a, b);
    b = clean(b.map(function (x, k) { return x - c * a[k]; }));
    return (base = [a, b]);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { less: 20 * Math.sqrt(2 - 2 * v.r), plus: 20 * Math.sqrt(2 + 2 * v.r), say: Math.abs(v.r - 0.5) < 1e-9 ? "even" : v.r > 0.5 ? "gain" : "loss" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = normals(), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      [CX, BX].forEach(function (x) {
        out.push('<rect fill="none" stroke="currentColor" stroke-opacity="0.35" x="' + (x - 100) + '" y="' + (CY - 100) + '" width="200" height="200"/>');
      });
      out.push(line(CX - 100, CY, CX + 100, CY, 'stroke="currentColor"', ' stroke-opacity="0.5"'), line(CX, CY - 100, CX, CY + 100, 'stroke="currentColor"', ' stroke-opacity="0.5"'));
      var heap = [], q = Math.sqrt(Math.max(0, 1 - v.r * v.r)), top = 1;
      for (k = 0; k < 25; k++) heap.push(0);
      for (k = 0; k < N; k++) {
        var x = 20 * p[0][k], y = 20 * (v.r * p[0][k] + q * p[1][k]), bin = Math.round((y - x) / 10) + 12;
        out.push("<circle " + ink("fill", "#1D4ED8") + ' fill-opacity="0.6" cx="' + (CX + S * x).toFixed(1) + '" cy="' + (CY - S * y).toFixed(1) + '" r="2.3"/>');
        if (bin >= 0 && bin < 25) { heap[bin]++; top = Math.max(top, heap[bin]); }
      }
      heap.forEach(function (n, i) {
        if (n) out.push("<rect " + ink("fill", "#B45309") + ' fill-opacity="0.55" x="' + (BX - 100 + 8 * i) + '" y="' + (CY + 100 - 165 * n / top).toFixed(1) + '" width="7.4" height="' + (165 * n / top).toFixed(1) + '"/>');
      });
      out.push(line(BX - 0.8 * m.less, CY + 90, BX + 0.8 * m.less, CY + 90, 'stroke="currentColor"', ' stroke-width="4"'));
      out.push(text(CX, 18, vi ? "sai số thứ hai theo sai số thứ nhất" : "second error against first error"));
      out.push(text(BX, 18, vi ? "hiệu của chúng" : "their difference"));
      [-100, 0, 100].forEach(function (e) { out.push(text(BX + 0.8 * e, CY + 116, t.num(e, 0))); });
      [-50, 0, 50].forEach(function (e) { out.push(text(CX + S * e, CY + 116, t.num(e, 0))); });
      out.push(text(W / 2, CY + 130, "kJ/mol"));
      return out.join("");
    },
  };
})());
