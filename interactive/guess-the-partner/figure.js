/* I2, chapter 9: the reader guesses for one of sixteen metal ions which partner holds it in the ground, and then sees the step between two
   halides and the ore. See figure.yaml. */
chbFigure("guess-the-partner", (function () {
  var W = 460, H = 280;
  var HUE = { H: "#0F6868", M: "#64748B", S: "#7C3AED" }, SIDE = { H: 1, M: 2, S: 3 };
  // element, charge as text and as number, class, log K1 with F and with Cl (null: none in the table), ore (1 oxygen, 2 both, 3 sulfur), names, mark: 1 poisonous, 2 second table, 3 comes with zinc
  var LIST = [["Mg", "²⁺", 2, "H", 2.05, null, 1, "magnesium(II)", "magnesium(II)", 0], ["Ca", "²⁺", 2, "H", 1.04, null, 1, "calcium(II)", "calcium(II)", 0],
    ["Al", "³⁺", 3, "H", 7.0, null, 1, "aluminium(III)", "nhôm(III)", 0], ["Cr", "³⁺", 3, "H", 5.2, 0.11, 1, "chromium(III)", "chromium(III)", 0],
    ["Mn", "²⁺", 2, "H", 1.6, 0.1, 1, "manganese(II)", "manganese(II)", 0], ["Fe", "³⁺", 3, "H", 6.04, 1.48, 1, "iron(III)", "sắt(III)", 0],
    ["Fe", "²⁺", 2, "M", 1.0, 0.14, 1, "iron(II)", "sắt(II)", 2], ["Co", "²⁺", 2, "M", 1.5, 0.54, 2, "cobalt(II)", "cobalt(II)", 0],
    ["Ni", "²⁺", 2, "M", 1.4, 0.41, 2, "nickel(II)", "nickel(II)", 0], ["Cu", "²⁺", 2, "M", 1.8, 0.2, 3, "copper(II)", "đồng(II)", 0],
    ["Zn", "²⁺", 2, "M", 1.3, 0.4, 3, "zinc(II)", "kẽm(II)", 0], ["Ag", "⁺", 1, "S", 0.4, 3.31, 3, "silver(I)", "bạc(I)", 0],
    ["Cd", "²⁺", 2, "S", 1.2, 1.98, 3, "cadmium(II)", "cadmium(II)", 3], ["Hg", "²⁺", 2, "S", 1.57, 7.3, 3, "mercury(II)", "thuỷ ngân(II)", 1],
    ["Sn", "²⁺", 2, "M", 4.49, 1.64, 1, "tin(II)", "thiếc(II)", 0], ["Pb", "²⁺", 2, "M", 1.85, 1.55, 3, "lead(II)", "chì(II)", 1]];

  function lit(c) { return "fill:color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function num(v, vi, plus) { var s = Math.abs(v).toFixed(2); return (v < 0 ? "−" : plus ? "+" : "") + (vi ? s.replace(".", ",") : s); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = LIST[v.ion - 1], say;
      if (!v.guess) say = "covered";
      else if (r[3] === "M") say = v.guess === 2 ? "open" : r[6] === 2 ? "both" : v.guess === r[6] ? "luck" : "middle";
      else say = v.guess === SIDE[r[3]] ? "hit" : v.guess === 2 ? "shy" : "miss";
      return { charge: r[2], done: v.guess ? 1 : 0, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = LIST[v.ion - 1], hue = m.done ? HUE[r[3]] : "#64748B", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x = 158, s;
      out.push('<circle cx="76" cy="74" r="46" fill="' + hue + '" fill-opacity="0.18" stroke="' + hue + '" stroke-width="2.4"/>');
      out.push('<text class="lab" x="76" y="82" text-anchor="middle" style="font-weight:bold;font-size:26px">' + r[0] + r[1] + "</text>", word(76, 146, vi ? r[8] : r[7], "middle"));
      [[1, vi ? "oxygen" : "oxygen", "#C2410C"], [2, "?", "#64748B"], [3, vi ? "lưu huỳnh" : "sulfur", "#A16207"]].forEach(function (q, i) {
        var a = x + 98 * i, on = v.guess === q[0];
        out.push('<rect x="' + a + '" y="42" width="90" height="36" rx="6" fill="' + q[2] + '" fill-opacity="' + (on ? 0.28 : 0.06) + '" stroke="' + q[2] + '" stroke-width="' + (on ? 2.6 : 1) + '"/>',
          word(a + 45, 65, q[1], "middle", on ? "font-weight:bold;" + lit(q[2]) : ""));
      });
      out.push(word(x, 30, vi ? "Bạn đoán:" : "Your guess:", "start"));
      out.push('<rect x="' + x + '" y="96" width="286" height="166" rx="8" fill="' + hue + '" fill-opacity="' + (m.done ? 0.07 : 0.2) + '" stroke="' + hue + '" stroke-width="1.4"/>');
      if (!m.done) { out.push(word(x + 143, 184, vi ? "còn che" : "covered", "middle", "fill:#6B7280")); return out.join(""); }
      out.push(word(x + 14, 122, (vi ? "Lớp: " : "Class: ") + (vi ? { H: "cứng", M: "giữa", S: "mềm" } : { H: "hard", M: "middle", S: "soft" })[r[3]], "start", "font-weight:bold;" + lit(hue)));
      out.push(word(x + 14, 148, (vi ? "Trong quặng: " : "In its ore: ") + (vi ? ["", "oxygen", "cả oxygen lẫn lưu huỳnh", "lưu huỳnh"] : ["", "oxygen", "oxygen and sulfur", "sulfur"])[r[6]], "start"));
      s = r[5] === null ? (vi ? "Chỉ có số cho F⁻: " : "Only a number for F⁻: ") + num(r[4], vi) : (vi ? "Bước từ F⁻ sang Cl⁻: " : "Step from F⁻ to Cl⁻: ") + num(r[5] - r[4], vi, true);
      out.push(word(x + 14, 174, s, "start"));
      if (r[5] !== null) out.push(word(x + 14, 200, r[4] > r[5] ? (vi ? "giữ fluoride chặt hơn" : "holds fluoride better") : (vi ? "giữ chloride chặt hơn" : "holds chloride better"), "start"));
      if (r[9] === 1 || r[9] === 3) out.push(word(x + 14, 226, vi ? "độc, ở đây chỉ có số liệu" : "poisonous, only data here", "start", "font-weight:bold;" + lit("#BE123C")));
      if (r[9] === 3) out.push(word(x + 14, 250, vi ? "đi kèm kẽm sulfide" : "comes with zinc sulfide", "start"));
      if (r[9] === 2) out.push(word(x + 14, 226, vi ? "số từ bảng thứ hai" : "numbers from the second table", "start"));
      return out.join("");
    },
  };
})());
