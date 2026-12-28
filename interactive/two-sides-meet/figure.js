/* M3, chapter 6: a p-n junction with nine layers on each side. The pairs vanish from the border outward, the ions stay. The chance of pair number k is
   exp(-k²/12N), as in the lab on paper of the chapter. The still twin is figs/M3/m3-06-two-sides-meet.py. */
chbFigure("two-sides-meet", (function () {
  var W = 440, H = 214, SIDE = 9, X0 = 22, STEP = 22, MID = X0 + SIDE * STEP, YT = 44, ROW = 40, BLUE = "#1D4ED8", RED = "#BE123C";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + ' 82%, var(--ink, #1a1a1a))'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.gone + 1, chance = 100 * Math.exp(-k * k / (12 * v.atoms));
      return { wide: v.gone / v.atoms, chance: chance, left: v.gone, all: 0, say: v.gone === 0 ? "start" : chance > 50 ? "easy" : chance > 5 ? "hard" : "still" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", h = ROW * 3, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, r, s, x, y, n, there, whole = Math.floor(v.gone / v.atoms);
      out.push('<rect x="' + X0 + '" y="' + YT + '" width="' + (SIDE - whole) * STEP + '" height="' + h + '" style="fill:' + BLUE + ';opacity:0.13"/>');
      out.push('<rect x="' + (MID + whole * STEP) + '" y="' + YT + '" width="' + (SIDE - whole) * STEP + '" height="' + h + '" style="fill:' + RED + ';opacity:0.13"/>');
      out.push('<rect x="' + X0 + '" y="' + YT + '" width="' + 2 * SIDE * STEP + '" height="' + h + '" fill="none" stroke-width="1.2" style="stroke:var(--ink, #1a1a1a)"/>');
      out.push('<path d="M' + MID + " " + (YT - 8) + "V" + (YT + h + 8) + '" stroke-width="2.4" style="stroke:var(--ink, #1a1a1a)"/>');
      out.push('<text class="lab" x="' + (X0 + MID) / 2 + '" y="28" text-anchor="middle">' + (vi ? "loại n" : "n-type") + "</text>");
      out.push('<text class="lab" x="' + (3 * MID - X0) / 2 + '" y="28" text-anchor="middle">' + (vi ? "loại p" : "p-type") + "</text>");
      for (s = -1; s <= 1; s += 2) {
        for (i = 0; i < SIDE; i++) {
          for (r = 0; r < v.atoms; r++) {
            n = i * v.atoms + r;
            there = n >= v.gone;
            x = MID + s * (i + 0.5) * STEP;
            y = YT + h / 2 + (r - (v.atoms - 1) / 2) * ROW;
            out.push('<rect x="' + (x - 6) + '" y="' + (y + 2) + '" width="12" height="12" stroke-width="1" style="fill:var(--bg, #fff);stroke:var(--ink, #1a1a1a)"/>');
            out.push('<path fill="none" stroke-width="1.6" d="M' + (x - 3.5) + " " + (y + 8) + "h7" + (s < 0 ? "M" + x + " " + (y + 4.5) + "v7" : "") + '" style="' + ink("stroke", s < 0 ? RED : BLUE) + '"/>');
            if (there) out.push('<circle cx="' + x + '" cy="' + (y - 8) + '" r="4.6" stroke-width="1.8" style="' + (s < 0 ? ink("fill", BLUE) + ";" + ink("stroke", BLUE) : "fill:var(--bg, #fff);" + ink("stroke", RED)) + '"/>');
          }
        }
      }
      y = H - 14;
      out.push('<circle cx="28" cy="' + (y - 4) + '" r="4.6" style="' + ink("fill", BLUE) + '"/><text class="lab" x="38" y="' + y + '">' + (vi ? "electron" : "electron") + "</text>");
      out.push('<circle cx="122" cy="' + (y - 4) + '" r="4.6" stroke-width="1.8" style="fill:var(--bg, #fff);' + ink("stroke", RED) + '"/><text class="lab" x="132" y="' + y + '">' + (vi ? "lỗ trống" : "electron hole") + "</text>");
      out.push('<rect x="244" y="' + (y - 10) + '" width="12" height="12" stroke-width="1" style="fill:var(--bg, #fff);stroke:var(--ink, #1a1a1a)"/><text class="lab" x="262" y="' + y + '">' + (vi ? "ion, không di chuyển" : "ion, cannot move") + "</text>");
      return out.join("");
    },
  };
})());
