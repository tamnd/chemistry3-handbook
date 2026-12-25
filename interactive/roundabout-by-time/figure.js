/* O3, chapter 13: the roundabout, a drawing by time. See figure.yaml. */
chbFigure("roundabout-by-time", (function () {

  var W = 460, H = 250, GX = 262, GY = 120, BLUE = "#1D4ED8", ORANGE = "#B45309", INK = "#334155", GREY = "#6B7280";
  var FAR = 58, NEAR = 7, REACH = 46;                             // pixels: C and I from the centre of mass, and the new bond

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  function ball(x, y, r, hex, name) {
    return '<circle class="bg" stroke-width="0" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '"/><circle fill-opacity="0.3" stroke-width="1.6" stroke="' + hex + '" fill="' + hex +
           '" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '"/>' + (name ? text("lab", x, y + 5, name) : "");
  }
  function soft(u) { u = Math.min(Math.max(u, 0), 1); return u * u * (3 - 2 * u); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { turn: 360 * soft((v.time - 22) / 56), say: v.time < 22 ? "come" : v.time < 78 ? "turn" : v.time < 90 ? "exchange" : "apart" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], a = m.turn * Math.PI / 180, ux = -Math.cos(a), uy = Math.sin(a), flip = soft((v.time - 78) / 10), away = 34 * soft((v.time - 86) / 28) / soft(0.5);
      var back = away * 126.904 / 50.488, wait = Math.sin(Math.PI * Math.min(Math.max((v.time - 22) / 56, 0), 1)), k;
      var cx = GX + FAR * ux - back, cy = GY + FAR * uy, ix = GX - NEAR * ux + away, iy = GY - NEAR * uy;
      var touch = GX - FAR - 58, sx = v.time < 22 ? 34 + (touch - 34) * v.time / 22 : touch - 26 * wait + (58 - REACH) * flip - back, sy = GY + 34 * wait;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<circle fill="none" stroke-width="1" stroke-dasharray="3 4" ' + ink("stroke", GREY) + ' cx="' + GX + '" cy="' + GY + '" r="' + (FAR + 24) + '"/>');
      out.push(line("", cx, cy, ix, iy, ' stroke-width="3" stroke-opacity="' + (1 - flip).toFixed(2) + '" ' + ink("stroke", INK)));
      out.push(line("", cx, cy, sx, sy, ' stroke-width="3" stroke-opacity="' + flip.toFixed(2) + '" ' + ink("stroke", INK)));
      out.push(ball(ix, iy, 27, ORANGE, flip > 0.5 ? "I⁻" : "I"));
      for (k = -1; k <= 1; k++) {                                   // the three H atoms: first away from I, at the end away from Cl
        var along = 13 * (1 - 2 * flip), wide = 23 * k, hx = cx + ux * along - uy * wide, hy = cy + uy * along + ux * wide;
        if (!k) { hx = cx + ux * along * 1.6; hy = cy + uy * along * 1.6 - 0.1; }
        out.push(line("", cx, cy, hx, hy, ' stroke-width="2" ' + ink("stroke", INK)), ball(hx, hy, 6, GREY));
      }
      out.push(ball(cx, cy, 11, INK, "C"), ball(sx, sy, 21, BLUE, flip > 0.5 ? "Cl" : "Cl⁻"));
      out.push(text("lab", W / 2, 236, vi ? "hình vẽ, không phải phim tính toán" : "a drawing, no computed film"));
      return out.join("");
    },
  };
})());
