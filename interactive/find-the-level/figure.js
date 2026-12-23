/* Q1, chapter 2: the curve for one trial energy in a well of 1 nm with walls of 5 eV; see figure.yaml. */
chbFigure("find-the-level", (function () {
  var W = 460, H = 260, X0 = 20, NM = 170, MID = 130, UP = 62, C = 0.0380998, WALL = 5;          // C: hbar^2/(2 m) in eV nm^2
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  // Left wall: exp(q (x + 1/2)). Inside: cos k(x + 1/2) + (q/k) sin k(x + 1/2). Right wall: a exp(q (x - 1/2)) + b exp(-q (x - 1/2)).
  function curve(E) {
    var k = Math.sqrt(E / C), q = Math.sqrt((WALL - E) / C), edge = Math.cos(k) + q / k * Math.sin(k), slope = -k * Math.sin(k) + q * Math.cos(k);
    var a = (edge + slope / q) / 2, b = (edge - slope / q) / 2, top = Math.sqrt(1 + q * q / k / k), back = Math.atan2(q, k);
    return { k: k, q: q, a: a, b: b, top: top, back: back };
  }
  function height(c, x) {                                       // in parts of the full height inside the well
    var y = x < -0.5 ? Math.exp(c.q * (x + 0.5)) : x <= 0.5 ? c.top * Math.cos(c.k * (x + 0.5) - c.back) : c.a * Math.exp(c.q * (x - 0.5)) + c.b * Math.exp(-c.q * (x - 0.5));
    return y / c.top;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = curve(v.energy), i, old = 1, now, nodes = 0, end = height(c, 1);
      for (i = 1; i <= 3000; i++) { now = height(c, -0.5 + i / 1000); if (now * old < 0) nodes += 1; if (now !== 0) old = now; }
      return { end: end, nodes: nodes, say: Math.abs(c.a / c.top) < 0.012 ? "near" : end > 0 ? "up" : "down" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', c = curve(v.energy), i, x, y, pts = "", ye;
      function px(x) { return X0 + NM * (x + 1); }
      out += '<rect fill-opacity="0.13" ' + ink("fill", "#475569") + ' x="' + X0 + '" y="24" width="' + NM / 2 + '" height="212"/><rect fill-opacity="0.13" ' + ink("fill", "#475569") + ' x="' + px(0.5) + '" y="24" width="' + NM / 2 + '" height="212"/>';
      out += line("axis", X0, MID, px(1), MID) + text("num", px(-0.75), 252, vi ? "tường" : "wall") + text("num", px(0), 252, vi ? "giếng, 1 nm" : "well, 1 nm") + text("num", px(0.75), 252, vi ? "tường" : "wall");
      for (i = 0; i <= 800; i++) {
        x = -1 + i / 400;
        y = MID - UP * height(c, x);
        if (y < 24 || y > 236) break;
        pts += (i ? "L" : "M") + t.f2(px(x)) + " " + t.f2(y);
      }
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", "#1D4ED8") + ' d="' + pts + '"/>';
      ye = 236 - 212 * v.energy / WALL;                           // the scale of the energy at the right
      out += line("axis", 410, 236, 410, 24) + line("tick", 406, 236, 414, 236) + line("tick", 406, 24, 414, 24) + text("num", 420, 240, "0", "start") + text("num", 420, 28, "5 eV", "start");
      return out + '<path ' + ink("fill", "#B45309") + ' d="M408 ' + t.f2(ye) + 'l-12 -5.5v11z"/>' + text("num", 410, 14, vi ? "năng lượng" : "energy");
    },
  };
})());
