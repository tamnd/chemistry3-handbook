/* Q1, chapter 8: an electron on its way through a cloud with one unit of charge; see figure.yaml. */
chbFigure("push-from-a-cloud", (function () {
  var W = 460, H = 250, CX = 118, CY = 118, UNIT = 25, X0 = 278, X1 = 440, Y0 = 208, TOP = 170;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function share(x) { return 1 - (1 + 2 * x + 2 * x * x) * Math.exp(-2 * x); }                // eq:hli-cloud-charge
  function energy(x) { return x < 1e-6 ? 1 : 1 / x - (1 + 1 / x) * Math.exp(-2 * x); }        // eq:hli-cloud-potential, in units of zeta

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { share: share(v.x), energy: energy(v.x), say: v.x === 0 ? "middle" : v.x < 1.2 ? "inside" : v.x < 2.5 ? "half" : "outside" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, x, r, pts = "", push = v.x === 0 ? 0 : 125 * m.share / (v.x * v.x), a = -0.55, ex = CX + UNIT * v.x * Math.cos(a), ey = CY + UNIT * v.x * Math.sin(a);
      function px(x) { return X0 + (X1 - X0) * x / 4; }
      function py(q) { return Y0 - TOP * q; }
      for (i = 0; i < 16; i++) {
        r = UNIT * 4 * (1 - i / 16);
        out += '<circle fill-opacity="' + (0.03 + 0.012 * i).toFixed(3) + '" ' + ink("fill", "#6D28D9") + ' cx="' + CX + '" cy="' + CY + '" r="' + t.f2(r) + '"/>';
      }
      if (v.x > 0) out += '<circle fill-opacity="0.35" stroke-width="1.4" ' + ink("fill", "#6D28D9") + ' cx="' + CX + '" cy="' + CY + '" r="' + t.f2(UNIT * v.x) + '"/>';
      out += '<circle fill="#0B1020" cx="' + (CX - 4) + '" cy="' + CY + '" r="4.5"/><circle fill="#0B1020" cx="' + (CX + 4) + '" cy="' + CY + '" r="4.5"/>';
      if (push > 2) {
        out += line("", ex, ey, ex + push * Math.cos(a), ey + push * Math.sin(a), ' stroke-width="2.6" ' + ink("stroke", "#B45309"));
        out += '<path ' + ink("fill", "#B45309") + ' transform="translate(' + t.f2(ex + push * Math.cos(a)) + " " + t.f2(ey + push * Math.sin(a)) + ") rotate(" + t.f2(a * 180 / Math.PI) + ')" d="M9 0L-1 -5V5z"/>';
      }
      out += '<circle fill="#fff" stroke="#1F2328" stroke-width="1.4" cx="' + t.f2(ex) + '" cy="' + t.f2(ey) + '" r="6"/><path stroke="#1F2328" stroke-width="1.4" d="M' + t.f2(ex - 3) + " " + t.f2(ey) + 'h6"/>';
      out += line("axis", X0, Y0, X1 + 8, Y0) + line("axis", X0, Y0, X0, py(1) - 8);
      for (i = 0; i <= 4; i++) out += line("tick", px(i), Y0, px(i), Y0 + 4) + text("num", px(i), Y0 + 18, String(i));
      for (i = 0; i <= 2; i++) out += line("tick", X0 - 4, py(i / 2), X0, py(i / 2)) + text("num", X0 - 8, py(i / 2) + 4, t.num(i / 2, i === 1 ? 1 : 0), "end");
      for (i = 0; i <= 160; i++) { x = i / 40; pts += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(share(x))); }
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", "#6D28D9") + ' d="' + pts + '"/>';
      out += line("", px(v.x), Y0, px(v.x), py(m.share), ' stroke-width="1.2" stroke-dasharray="3 3" ' + ink("stroke", "#1F2328"));
      out += '<circle r="4.5" ' + ink("fill", "#1F2328") + ' cx="' + t.f2(px(v.x)) + '" cy="' + t.f2(py(m.share)) + '"/>';
      return out + text("num", X0 - 30, 16, vi ? "phần nằm bên trong" : "share inside", "start") + text("num", X1 + 8, 242, vi ? "khoảng cách x = ζr" : "distance x = ζr", "end");
    },
  };
})());
