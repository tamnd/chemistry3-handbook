/* I1, chapter 1: walk down group 13, 14 or 15, one row at a time; see figure.yaml.
   The still picture is figs/I1/i1-01-two-steps-forward-one-back.py. */
chbFigure("walk-down-a-group", (function () {
  var W = 440, H = 270, X0 = 64, X1 = 420, Y0 = 226, Y1 = 34, HUE = ["#1D4ED8", "#B45309", "#0D9488"], RED = "#BE123C";
  var NAMES = ["B Al Ga In Tl", "C Si Ge Sn Pb", "N P As Sb Bi"].map(function (r) { return r.split(" "); });
  // for each group: the radius in pm, the first electron and all outer electrons in kJ/mol, rows 2 to 6
  var DATA = [[[84.0, 121.0, 122.0, 142.0, 145], [800.6371191530702, 577.5389099586002, 578.8446459581802, 558.2984611274883, 589.3601288248781], [6887.454819782761, 5138.997996447487, 5522.839900585888, 5084.865363991155, 5440.671573418114]],
    [[76.0, 111.0, 120.0, 139.0, 146], [1086.4526274468503, 786.5175521359616, 762.1796095353523, 708.5803672920462, 715.6008233792284], [14282.215332508658, 9950.756147506117, 9996.569795329997, 8994.650958398775, 9331.968590593699]],
    [[71.0, 107.0, 119.0, 139.0, 148], [1402.3303601252555, 1011.8113815481544, 944.451497723226, 830.5832716831547, 702.9454309255739], [25756.207513334273, 17070.937158319608, 16368.42301682861, 14411.231466235575, 14452.081136692543]]];
  var AXES = [[[60, 160, 20], [60, 160, 20], [60, 160, 20]], [[400, 1600, 200], [400, 1600, 200], [400, 1600, 200]], [[4500, 7500, 500], [8000, 15000, 1000], [12000, 27000, 3000]]];
  var WORDS = {
    en: { group: "group ", row: "row", unit: ["radius of the atom, pm", "first electron, kJ/mol", "all outer electrons, kJ/mol"] },
    vi: { group: "nhóm ", row: "chu kì", unit: ["bán kính nguyên tử, pm", "electron thứ nhất, kJ/mol", "mọi electron lớp ngoài, kJ/mol"] },
  };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  // forward is the usual way: the radius grows and a price falls
  function judge(list, property, row) {
    var a = list[row - 3], f = (list[row - 2] - a) * (property ? -1 : 1);
    return row === 2 ? "top" : f < 0 ? "back" : f < 0.05 * a ? "short" : "down";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var list = DATA[v.group - 13][v.property], i = v.row - 2;
      return { value: list[i], step: i ? list[i] - list[i - 1] : 0, say: judge(list, v.property, v.row) };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang === "vi" ? "vi" : "en"], g = v.group - 13, list = DATA[g][v.property], axis = AXES[v.property][g], out = [], y, i, back;
      function px(r) { return X0 + (X1 - X0) * (r - 1.6) / 4.8; }
      function py(u) { return Y0 - (Y0 - Y1) * (u - axis[0]) / (axis[1] - axis[0]); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (y = axis[0]; y <= axis[1]; y += axis[2]) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(py(y)) + '" x2="' + X1 + '" y2="' + t.f2(py(y)) + '"/>', text("num", X0 - 6, t.f2(py(y) + 4), String(y), "end"));
      }
      for (i = 2; i < 7; i++) out.push(text("num", t.f2(px(i)), Y0 + 17, String(i)));
      out.push(text("num", X1, Y0 + 34, w.row, "end"), text("num", 14, 18, w.unit[v.property], "start"), text("lab", X1, 18, w.group + v.group, "end"));
      for (i = 3; i <= v.row; i++) {
        back = judge(list, v.property, i) === "back";
        out.push('<line x1="' + t.f2(px(i - 1)) + '" y1="' + t.f2(py(list[i - 3])) + '" x2="' + t.f2(px(i)) + '" y2="' + t.f2(py(list[i - 2])) + '" stroke-width="' + (back ? 4 : 2.4) + '" ' + ink("stroke", back ? RED : HUE[g]) + "/>");
      }
      for (i = 2; i <= v.row; i++) {
        out.push('<circle cx="' + t.f2(px(i)) + '" cy="' + t.f2(py(list[i - 2])) + '" r="5" ' + ink("fill", HUE[g]) + "/>", text("lab", t.f2(px(i) + (i === 2 ? 14 : 0)), t.f2(py(list[i - 2]) - (i === 2 ? -4 : 12)), NAMES[g][i - 2], i === 2 ? "start" : "middle"));
      }
      if (v.row < 6) out.push(text("lab", t.f2(px(v.row + 1)), 60, "?"));
      return out.join("");
    },
  };
})());
