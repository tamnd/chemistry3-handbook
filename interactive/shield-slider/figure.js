/* P1, chapter 8: the pull that is left for an outer electron, by the rules of Slater for s and p electrons; see
   figure.yaml. The still picture is figs/P1/p1-08-shield-slider.py. */
chbFigure("shield-slider", (function () {
  var W = 400, H = 236, SHIELD = "#B3471B", LEFT = "#0F6868", CLOUD = "#8FA3B0", ELECTRON = "#1D4ED8";
  var ROOM = [2, 8, 8, 2], RADIUS = [26, 47, 68, 88], CX = 170, CY = 98, X0 = 20, CELL = 18, Y0 = 200;

  function shells(n) {
    var out = [], i;
    for (i = 0; i < 4 && n > 0; i++) { out.push(Math.min(n, ROOM[i])); n -= ROOM[i]; }
    return out;
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function bar(a, b, hex, alpha) {
    if (b - a < 0.01) return "";
    return '<rect x="' + (X0 + CELL * a) + '" y="' + Y0 + '" width="' + CELL * (b - a) + '" height="16" fill-opacity="' + alpha + '" ' + ink("fill", hex) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shells(v.z - v.q), m = s.length - 1, k = m < 0 ? 0 : s[m], deep = 0, own, i, inner = 0;
      for (i = 0; i < m; i++) { deep += s[i] * (i === m - 1 ? 0.85 : 1); inner += s[i]; }
      own = k > 1 ? (k - 1) * (m === 0 ? 0.30 : 0.35) : 0;
      return { z: v.z, shells: s, deep: deep, own: own, hidden: deep + own, left: k ? v.z - deep - own : 0, inner: inner, k: k,
        say: !k ? "none" : k === 1 && !inner ? "one" : k === 1 ? "first" : "same" };
    },
    draw: function (v, m, t) {
      var out = [], i, x, len, vi = t.lang === "vi";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = m.shells.length - 1; i >= 0; i--) {
        out.push('<circle cx="' + CX + '" cy="' + CY + '" r="' + RADIUS[i] + '" fill="' + CLOUD + '" fill-opacity="' + [0.5, 0.34, 0.24, 0.16][i] +
          '" stroke-width="0.8" ' + ink("stroke", CLOUD) + "/>");
        out.push(text("num", CX, CY + RADIUS[i] - 5, m.shells[i]));
      }
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="11" ' + ink("fill", SHIELD) + "/>");
      out.push('<text x="' + CX + '" y="' + (CY + 3.8) + '" text-anchor="middle" font-size="11" fill="#fff">' + v.z + "+</text>");
      if (m.k) {
        // the arrow has one scale for all atoms; where it is longer than the way to the nucleus, it starts farther out
        len = 8 * m.left; x = CX + Math.max(RADIUS[m.shells.length - 1], 13 + len);
        out.push('<line stroke-width="2.6" ' + ink("stroke", LEFT) + ' x1="' + t.f2(x) + '" y1="' + CY + '" x2="' + t.f2(x - len + 6) + '" y2="' + CY + '"/>');
        out.push('<path ' + ink("fill", LEFT) + ' d="M' + t.f2(x - len) + " " + CY + "l9 -4.5v9Z" + '"/>');
        out.push('<circle cx="' + t.f2(x) + '" cy="' + CY + '" r="5" ' + ink("fill", ELECTRON) + "/>");
        out.push('<line stroke="#fff" stroke-width="1.3" x1="' + t.f2(x - 2.8) + '" y1="' + CY + '" x2="' + t.f2(x + 2.8) + '" y2="' + CY + '"/>');
        out.push(text("lab", t.f2(x + 11), CY + 4, t.num(m.left, 2), "start"));
      }
      // one box for each proton
      out.push(bar(0, m.deep, SHIELD, 0.65) + bar(m.deep, m.hidden, SHIELD, 0.3) + (m.k ? bar(m.hidden, v.z, LEFT, 1) : ""));
      for (i = 0; i <= v.z; i++) out.push('<line class="axis" x1="' + (X0 + CELL * i) + '" y1="' + Y0 + '" x2="' + (X0 + CELL * i) + '" y2="' + (Y0 + 16) + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X0 + CELL * v.z) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + (Y0 + 16) + '" x2="' + (X0 + CELL * v.z) + '" y2="' + (Y0 + 16) + '"/>');
      if (m.hidden > 1.5) out.push(text("num", X0 + CELL * m.hidden / 2, Y0 + 29, vi ? "bị che" : "hidden"));
      if (m.k) out.push(text("num", X0 + CELL * (m.hidden + m.left / 2), Y0 + 29, vi ? "còn lại" : "left"));
      return out.join("");
    },
  };
})());
