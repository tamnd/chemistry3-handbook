/* F1, chapter 13: the balance of ethanoic acid with 0.10 mol/L as a cubic in x, the oxonium in mmol/L. The slider sets the
   start, and tangents are followed until they stand still. The start decides at which of the three roots they end; see
   figure.yaml. The colours are those of the chapter (figs/F1/_f1_13.py), mixed with the ink of the page. */
chbFigure("tangent-start", (function () {
  var W = 400, H = 236, PLUS = "#B3471B", ROOT = "#0F6868";
  var K = 1000 * Math.pow(10, -4.76), KC = K * 100, KW = 1e-8;
  var X0 = 14, X1 = 388, Y0 = 118, LEFT = -3, RIGHT = 3, S = 42;

  function f(x) { return x * x * x + K * x * x - (KW + KC) * x - KW * K; }
  function d(x) { return 3 * x * x + 2 * K * x - (KW + KC); }
  function X(x) { return X0 + (X1 - X0) * (x - LEFT) / (RIGHT - LEFT); }
  function Y(y) { return Y0 - S * y; }
  function clip(p) { return Math.max(LEFT, Math.min(RIGHT, p)); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle" ' + (extra || "") + ">" + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.start, path = [x], n = 0, last = x + 1;
      while (n < 60 && Math.abs(x - last) > 1e-6) { last = x; x = x - f(x) / d(x); path.push(x); n++; }
      return { start: v.start, first: path[1], steps: n, end: x, path: path, say: x > 1 ? "right" : x < -1 ? "negative" : "zero" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], r = "", open = false, i, x, y, a, b, k, op;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = LEFT; i <= RIGHT; i++) {
        out.push('<line class="grid" x1="' + t.f2(X(i)) + '" y1="16" x2="' + t.f2(X(i)) + '" y2="206"/>');
        out.push(text("num", X(i), 220, t.num(i, 0)));
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push(text("lab", X1 - 34, 233, '<tspan class="it">x</tspan> (mmol/L)'));
      for (i = 0; i <= 400; i++) {
        x = LEFT + (RIGHT - LEFT) * i / 400; y = Y(f(x));
        if (y < 16 || y > 206) { open = false; continue; }
        r += (open ? " L" : " M") + t.f2(X(x)) + " " + t.f2(y); open = true;
      }
      out.push('<path fill="none" class="line" d="' + r + '"/>');
      // the tangents: only the part inside the frame
      for (k = 0; k < Math.min(5, m.path.length - 1); k++) {
        a = m.path[k]; b = m.path[k + 1]; op = (1 - 0.17 * k).toFixed(2);
        var ax = a, ay = f(a), bx = b, by = 0, s;
        if (Math.abs(ax) > 3 && Math.abs(bx) > 3 && ax * bx > 0) continue;
        if (ay > 2.4) { s = (2.4 - ay) / (by - ay); ax = ax + s * (bx - ax); ay = 2.4; }
        if (ay < -2.1) { s = (-2.1 - ay) / (by - ay); ax = ax + s * (bx - ax); ay = -2.1; }
        if (Math.abs(bx) > 3) { s = (clip(bx) - ax) / (bx - ax); by = ay + s * (by - ay); bx = clip(bx); }
        if (Math.abs(ax) > 3) { s = (clip(ax) - bx) / (ax - bx); ay = by + s * (ay - by); ax = clip(ax); }
        out.push('<line stroke-width="1.5" opacity="' + op + '" ' + ink("stroke", PLUS) + ' x1="' + t.f2(X(ax)) + '" y1="' + t.f2(Y(ay)) + '" x2="' + t.f2(X(bx)) + '" y2="' + t.f2(Y(by)) + '"/>');
        if (Math.abs(b) <= 3) out.push('<circle r="2.6" opacity="' + op + '" ' + ink("fill", PLUS) + ' cx="' + t.f2(X(b)) + '" cy="' + Y0 + '"/>');
      }
      out.push('<circle r="4" ' + ink("fill", PLUS) + ' cx="' + t.f2(X(v.start)) + '" cy="' + Y0 + '"/>');
      out.push(text("lab", X(v.start), Y0 + 17, vi ? "đầu" : "start"));
      out.push('<circle r="5.5" fill="none" stroke-width="2" ' + ink("stroke", ROOT) + ' cx="' + t.f2(X(m.end)) + '" cy="' + Y0 + '"/>');
      out.push(text("lab", X(m.end), Y0 - 10, vi ? "cuối" : "end"));
      return out.join("");
    }
  };
})());
