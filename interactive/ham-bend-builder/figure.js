/* O3, chapter 7: a model of two ways side by side or two steps in a row, each with a straight Hammett line. The still pictures are
   figs/O3/o3-07-two-ways-add.py and o3-07-two-steps-in-a-row.py. */
chbFigure("ham-bend-builder", (function () {
  var W = 460, H = 296, X0 = 48, X1 = 440, Y0 = 250, Y1 = 34, TOP = 2.5, LOW = -2.5, IN = "#1D4ED8", OUT = "#B45309";

  function X(s) { return X0 + (X1 - X0) * (s + 0.8) / 1.6; }
  function Y(v) { return Y0 - (Y0 - Y1) * (v - LOW) / (TOP - LOW); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra ? " " + extra : "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function plane(out, xs, ys, xname, t) {
    var i;
    for (i = 0; i < ys.length; i++) out.push(line("grid", X0, Y(ys[i]), X1, Y(ys[i])), text("num", X0 - 7, Y(ys[i]) + 4, t.num(ys[i], 0), "end"));
    for (i = 0; i < xs.length; i++) out.push(line("grid", X(xs[i]), Y0, X(xs[i]), Y1), text("num", X(xs[i]), Y0 + 16, t.num(xs[i], xs[i] ? 1 : 0)));
    out.push(line("axis", X0, Y0, X1 + 6, Y0), line("axis", X0, Y0, X0, Y1 - 6));
    out.push(text("lab", (X0 + X1) / 2, Y0 + 34, xname), text("lab", X0 - 4, Y1 - 12, 'lg(<tspan class="it">k</tspan>/<tspan class="it">k</tspan><tspan dy="3" font-size="75%">0</tspan><tspan dy="-3">)</tspan>', "start"));
  }
  function sign(v) { return v.row ? -1 : 1; }
  function ten(x) { return Math.pow(10, x); }
  // each line passes half of the whole at sigma 0 (side by side), or twice the whole (in a row)
  function own(v, slope, s) { return slope * s - sign(v) * Math.log(2) / Math.LN10; }
  function whole(v, s) { var e = sign(v); return e * Math.log(ten(e * own(v, v.one, s)) + ten(e * own(v, v.two, s))) / Math.LN10; }
  function steep(v, s) {
    var a = ten(sign(v) * v.one * s), b = ten(sign(v) * v.two * s);
    return (v.one * a + v.two * b) / (a + b);
  }
  function curve(f) {
    var parts = [[]], k, s, y;
    for (k = 0; k <= 160; k++) {
      s = -0.8 + k / 100;
      y = f(s);
      if (y >= LOW && y <= TOP) parts[parts.length - 1].push(X(s).toFixed(2) + "," + Y(y).toFixed(2));
      else if (parts[parts.length - 1].length) parts.push([]);
    }
    return parts.filter(function (p) { return p.length > 1; });
  }
  function put(f, extra) { return curve(f).map(function (p) { return '<polyline fill="none" ' + extra + ' points="' + p.join(" ") + '"/>'; }).join(""); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { left: steep(v, -0.6), right: steep(v, 0.6), say: v.one === v.two ? "line" : v.row ? "down" : "up" }; },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      plane(out, [-0.8, -0.4, 0, 0.4, 0.8], [-2, -1, 0, 1, 2], "σ", t);
      out.push(put(function (s) { return own(v, v.one, s); }, 'stroke-width="1.6" stroke-dasharray="6 4" ' + ink("stroke", OUT)));
      out.push(put(function (s) { return own(v, v.two, s); }, 'stroke-width="1.6" stroke-dasharray="2 4" ' + ink("stroke", IN)));
      out.push(put(function (s) { return whole(v, s); }, 'class="path" stroke-width="2.6"'));
      out.push(text("lab", 250, 22, vi ? "đường 1" : "line 1", "middle", ink("fill", OUT)), text("lab", 320, 22, vi ? "đường 2" : "line 2", "middle", ink("fill", IN)));
      out.push(text("lab", 440, 22, vi ? "mô hình" : "model", "end"));
      return out.join("");
    },
  };
})());
