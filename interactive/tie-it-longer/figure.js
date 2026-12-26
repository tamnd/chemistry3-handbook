/* I2, chapter 11: how strong a solution the second hand of a chain is at the metal, against a free ligand. The seven numbers are the mean of two runs
   of the model arm() in figs/I2/_i2_11.py with 600,000 chains each. The still picture is in figs/I2/i2-11-hand.py. See figure.yaml. */
chbFigure("tie-it-longer", (function () {
  var W = 460, H = 290, X = 48, Y = 236, WIDE = 210, LOW = -3, HIGH = 1.3, TALL = 196;
  var REACH = [7.78, 3.69, 1.49, 0.66, 0.32, 0.17, 0.175];                    // mol/L, for 2 to 8 carbon atoms
  var CHAIN = "#0F6868", FREE = "#1D4ED8";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>'; }
  function px(n) { return X + 18 + (WIDE - 36) * (n - 2) / 6; }
  function py(log) { return Y - TALL * (log - LOW) / (HIGH - LOW); }
  function log10(a) { return Math.log(a) / Math.LN10; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var near = REACH[v.n - 2], free = Math.pow(10, v.free), times = near / free;
      return { near: near, free: free, times: times, ring: v.n + 3, say: times > 10 ? "chain" : times > 1 ? "close" : "other" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n, k, d = "", x, y, last = [330, 150];
      [-3, -2, -1, 0, 1].forEach(function (g) { out.push(line("grid", X, py(g), X + WIDE, py(g)), text("num", X - 6, py(g) + 4, g < 0 ? t.num(Math.pow(10, g), -g) : String(Math.pow(10, g)), "end")); });
      out.push(line("axis", X, Y, X + WIDE, Y), line("axis", X, Y, X, py(HIGH)), text("num", 10, 22, "mol/L", "start"));
      out.push(text("num", X + WIDE, H - 14, vi ? "số carbon trong chuỗi" : "carbon atoms in the chain", "end"));
      out.push('<line x1="' + X + '" y1="' + py(v.free).toFixed(1) + '" x2="' + (X + WIDE) + '" y2="' + py(v.free).toFixed(1) + '" stroke-width="2" stroke-dasharray="5 4" ' + ink("stroke", FREE) + "/>");
      for (n = 2; n <= 8; n++) {
        y = py(log10(REACH[n - 2]));
        out.push(text("num", px(n), Y + 18, String(n)), '<circle cx="' + px(n).toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + (n === v.n ? 7 : 4) + '" ' + ink("fill", CHAIN) + ' fill-opacity="' + (n === v.n ? 1 : 0.5) + '"/>');
      }
      // The chain: a zigzag of n carbon atoms from the first hand to the second.
      out.push('<line x1="300" y1="196" x2="318" y2="164" stroke="#8A94A3" stroke-width="4"/>', '<circle cx="292" cy="210" r="20" fill="#CBD5E1" stroke="#475569"/>');
      out.push('<text x="292" y="215" text-anchor="middle" font-size="14" fill="#1F2328">Ni</text>');
      last = [324, 153]; d = "M324 153";
      for (k = 1; k <= v.n + 1; k++) { x = 324 + 13 * k; y = 153 - (k % 2 ? 18 : 0); d += "L" + x + " " + y; last = [x, y]; }
      out.push('<path d="' + d + '" fill="none" stroke-width="3" stroke-linejoin="round" ' + ink("stroke", CHAIN) + "/>");
      [[324, 153], last].forEach(function (p) { out.push('<circle cx="' + p[0] + '" cy="' + p[1] + '" r="9" ' + ink("fill", CHAIN) + '/><text x="' + p[0] + '" y="' + (p[1] + 4) + '" text-anchor="middle" font-size="12" fill="#ffffff">N</text>'); });
      out.push('<circle cx="334" cy="222" r="9" fill="none" stroke="#8A94A3" stroke-width="1.6" stroke-dasharray="3 3"/>');
      out.push(text("num", 350, 227, vi ? "chỗ trống" : "the free place", "start"));
      out.push(text("num", W - 12, 40, vi ? "chuỗi: các chấm" : "the chain: dots", "end", " " + ink("fill", CHAIN)));
      out.push(text("num", W - 12, 60, vi ? "phối tử tự do: nét đứt" : "a free ligand: dashes", "end", " " + ink("fill", FREE)));
      return out.join("");
    },
  };
})());
