/* P2, chapter 9: sodium hydroxide goes into a weak acid, as a curve and as a flask with twelve particles of the acid. */
chbFigure("titration-weak", (function () {
  var W = 400, H = 240, KW = 1e-14, X0 = 32, X1 = 250, Y0 = 200, Y1 = 24, END = 40, HA = "#C9CED6", A = "#8FA9CB", OH = "#2F5D9B";
  // the cells of a grid of 4 by 5 in a mixed order: twelve for the acid, eight for the free hydroxide
  var CELL = [5, 14, 3, 16, 9, 0, 18, 7, 12, 1, 10, 19, 6, 13, 2, 17, 8, 11, 4, 15];

  // The charges: h + sodium = KW/h + base partner. The left side less the right side falls with the pH.
  function ph(v, pka) {
    var k = Math.pow(10, -pka), lo = 0, hi = 14, i, x, h;
    for (i = 0; i < 60; i++) {
      x = (lo + hi) / 2;
      h = Math.pow(10, -x);
      if (h + 0.1 * v / (25 + v) - KW / h - 2.5 / (25 + v) * k / (k + h) > 0) lo = x; else hi = x;
    }
    return (lo + hi) / 2;
  }
  function X(v) { return X0 + (X1 - X0) * v / END; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 14; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x, y, u, w) {
    return '<line class="' + c + '" x1="' + x.toFixed(2) + '" y1="' + y.toFixed(2) + '" x2="' + u.toFixed(2) + '" y2="' + w.toFixed(2) + '"/>';
  }
  function disc(x, y, r, fill, more) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + fill + '" stroke="#1a1a1a" stroke-width="0.8"' + (more || "") + "/>";
  }
  function particle(kind, x, y) {
    if (kind === "HA") return disc(x + 8.5, y - 4, 4.6, "#DCEBEA", ' style="fill:var(--accent-soft, #e3f1f0)"') + disc(x, y, 9, HA);
    if (kind === "OH") return disc(x, y, 6, OH);
    return disc(x, y, 9, A) + '<path d="M' + (x - 4).toFixed(1) + " " + y.toFixed(1) + 'h8" stroke="#1a1a1a" stroke-width="1.3"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = ph(v.v, v.pka), h = Math.pow(10, -p), base = 1 / (1 + Math.pow(10, v.pka - p));
      return { ph: p, acid: 100 * (1 - base), base: 100 * base, oh: KW / h * (25 + v.v),
        say: v.v === 0 ? "start" : Math.abs(v.v - 25) < 0.05 ? "equal" : v.v > 25 ? "after" : v.v >= 22.7 ? "near" : v.v < 2.3 ? "first" : "buffer" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = [], i, n, c;
      out.push('<rect class="fill-soft" x="' + t.f2(X(2.3)) + '" y="' + Y1 + '" width="' + t.f2(X(22.7) - X(2.3)) + '" height="' + (Y0 - Y1) + '"/>');
      [2, 4, 6, 8, 10, 12, 14].forEach(function (p) { out.push(line("grid", X0, Y(p), X1, Y(p)), text("num", X0 - 5, Y(p) + 3.5, p, "end")); });
      out.push(text("num", X0 - 5, Y0 + 3.5, 0, "end"));
      [0, 12.5, 25, 37.5].forEach(function (x) { out.push(text("num", X(x), Y0 + 14, t.num(x, x ? 1 : 0))); });
      out.push(line("axis", X0, Y0, X1 + 4, Y0), line("axis", X0, Y0, X0, Y1 - 6));
      out.push(text("lab", X0 + 6, Y1 - 9, "pH", "start"), text("lab", X1, Y0 + 30, vi ? "NaOH thêm vào, mL" : "NaOH added, mL", "end"));
      out.push(line("ref", X(0), Y(v.pka), X(12.5), Y(v.pka)), line("ref", X(12.5), Y(v.pka), X(12.5), Y0));
      for (i = 0; i <= 400; i++) pts.push(t.f2(X(i / 10)) + "," + t.f2(Y(ph(i / 10, v.pka))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot" r="4.4" cx="' + t.f2(X(v.v)) + '" cy="' + t.f2(Y(m.ph)) + '"/>');
      // the flask
      out.push('<rect class="box" x="270" y="' + Y1 + '" width="118" height="146" rx="6"/>');
      n = Math.round(0.12 * m.acid);
      for (i = 0; i < 12 + Math.round(12 * m.oh / 2.5); i++) {
        c = CELL[i];
        out.push(particle(i >= 12 ? "OH" : i < n ? "HA" : "A", 285 + 28 * (c % 4), Y1 + 18 + 27.5 * Math.floor(c / 4)));
      }
      [["HA", "HA", 276], ["A", "A⁻", 322], ["OH", "OH⁻", 358]].forEach(function (r) {
        out.push(particle(r[0], r[2], 189), text("num", r[2] + (r[0] === "HA" ? 15 : 12), 192.5, r[1], "start"));
      });
      return out.join("");
    },
  };
})());
