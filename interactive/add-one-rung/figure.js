/* Q2, chapter 3: how far four numbers of water move with one more step on the ladder of Dunning; see figure.yaml. */
chbFigure("add-one-rung", (function () {
  /* the numbers of data/Q2/water-ladder and data/Q2/set-trials for the rungs D, T, Q and 5; the last polarizability was not computed */
  var K = [24, 58, 115, 201], HF = [], MP2 = [], DIPOLE = [], PULL = [];
  var W = 460, H = 270, X0 = 214, X1 = 448, LOW = -3, HIGH = 2, KJ = 2625.4996, RED = "#BE123C", GREY = "#6B7280", BLUE = "#1D4ED8", ORANGE = "#B45309";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function px(k) { return X0 + (X1 - X0) * (k - LOW) / (HIGH - LOW); }
  function moved(list, i) { return i < list.length ? 100 * Math.abs((list[i] - list[i - 1]) / list[i]) : null; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = Math.round(v.rung) - 2, dipole = moved(DIPOLE, i);
      return { hf: (HF[i - 1] - HF[i]) * KJ, mp2: (MP2[i - 1] - MP2[i]) * KJ, dipole: DIPOLE[i] - DIPOLE[i - 1], price: Math.pow(K[i] / K[i - 1], 4), say: i === 1 ? "first" : i === 2 ? "second" : "third" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i = Math.round(v.rung) - 2, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, r, y, p, names = "DTQ5", rows;
      out += text("num", 10, 18, (vi ? "từ " : "from ") + "cc-pV" + names.charAt(i - 1) + "Z" + (vi ? " lên " : " to ") + "cc-pV" + names.charAt(i) + "Z, " + K[i - 1] + (vi ? " lên " : " to ") + K[i] + (vi ? " hàm" : " functions"), "start");
      out += line("axis", X0, 222, X1, 222);
      for (k = LOW; k <= HIGH; k += 1) out += line("tick", px(k), 222, px(k), 227) + text("num", px(k), 241, t.num(Math.pow(10, k), Math.max(0, -k)) + "%");
      out += text("num", (X0 + X1) / 2, 261, vi ? "mức thay đổi" : "how far it moved");
      rows = [[vi ? "năng lượng HF" : "HF energy", HF, GREY, 5, " Eh"], [vi ? "phần thêm của MP2" : "what MP2 adds", MP2, RED, 4, " Eh"], [vi ? "momen lưỡng cực" : "dipole moment", DIPOLE, BLUE, 3, " D"], [vi ? "độ phân cực" : "polarizability", PULL, ORANGE, 3, " Å³"]];
      for (k = 0; k < 4; k += 1) {
        r = rows[k];
        y = 42 + 44 * k;
        out += text("num", 10, y + 13, r[0], "start");
        if (i >= r[1].length) { out += text("num", X0 + 6, y + 21, vi ? "không tính ở đây" : "not computed here", "start"); continue; }
        out += text("num", 10, y + 29, t.num(r[1][i - 1], r[3]) + " → " + t.num(r[1][i], r[3]) + r[4], "start");
        p = Math.log(moved(r[1], i)) / Math.LN10;
        out += '<rect x="' + X0 + '" y="' + (y + 5) + '" width="' + Math.max(1, px(p) - X0).toFixed(1) + '" height="22" fill-opacity="0.55" stroke-width="1" ' + ink("fill", r[2]) + "/>";
      }
      return out;
    },
  };
})());
