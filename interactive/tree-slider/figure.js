/* A2, chapter 8: a tree with two steps, and the signal at its feet; see figure.yaml. */
chbFigure("tree-slider", (function () {
  var W = 440, H = 290, MID = 220, HZ = 9.6, Y0 = 256, TOP = 100;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = Math.max(v.one, v.two), b = Math.min(v.one, v.two), gap = a - b;
      return { large: a, small: b, gap: gap, width: a + b, say: gap === 0 ? "equal" : gap < 1.5 ? "broad" : "four" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', pts = "", i, f, y, s, u, x, z;
      var A = ' stroke-width="1.8" ' + ink("stroke", "#0F766E"), B = ' stroke-width="1.8" ' + ink("stroke", "#BE123C"), K = ' stroke-width="2" ' + ink("stroke", "#1F2328");
      out += line("", MID, 10, MID, 20, K);
      for (s = -1; s <= 1; s += 2) {
        x = MID + s * m.large / 2 * HZ;
        out += line("", MID, 20, x, 58, A) + line("", x, 58, x, 68, K);
        for (u = -1; u <= 1; u += 2) { z = x + u * m.small / 2 * HZ; out += line("", x, 68, z, 106, B) + line("", z, 106, z, 116, K); }
      }
      out += text("lab", 8, 44, t.num(m.large, 1) + " Hz", "start") + text("lab", 8, 92, t.num(m.small, 1) + " Hz", "start");
      out += line("axis", 12, Y0, W - 12, Y0);
      for (i = -20; i <= 20; i += 10) out += line("tick", MID - i * HZ, Y0, MID - i * HZ, Y0 + 4) + text("num", MID - i * HZ, Y0 + 18, (i < 0 ? "−" : "") + t.num(Math.abs(i), 0) + (i === 0 ? " Hz" : ""));
      for (i = 0; i <= 1040; i++) {
        f = i / 25 - 20.8; y = 0;
        for (s = -1; s <= 1; s += 2) for (u = -1; u <= 1; u += 2) y += 0.25 / (Math.pow(f - s * m.large / 2 - u * m.small / 2, 2) + 0.25);      // each line is 1 Hz wide
        pts += (i ? "L" : "M") + t.f2(MID + f * HZ) + " " + t.f2(Y0 - TOP * y / 2);
      }
      return out + '<path fill="none" stroke-width="1.8" ' + ink("stroke", "#1D4ED8") + ' d="' + pts + '"/>';
    },
  };
})());
