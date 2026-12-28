/* A3, chapter 14: eight samples, five questions, and the rows that each question throws out. See figure.yaml. */
chbFigure("rule-them-out", (function () {

  var W = 460, H = 322;
  var ROWS = {
    en: ["scale", "coloured light", "glow", "flame", "plasma", "X-ray fluorescence", "infrared light", "Raman light", "thin layer", "gas column", "liquid column", "mass spectrometer", "electrode", "two pans"],
    vi: ["cái cân", "ánh sáng màu", "huỳnh quang", "ngọn lửa", "plasma", "huỳnh quang tia X", "ánh sáng hồng ngoại", "ánh sáng Raman", "lớp mỏng", "cột khí", "cột lỏng", "máy đo phổ khối lượng", "điện cực", "hai cái khay"]
  };
  var ASK = {
    en: ["No question is asked yet.", "Atoms, molecules or the whole?", "Does the sample fit in?", "May a part be used up?", "Does it see our substance among the others?", "Is it good enough, and what does it cost?"],
    vi: ["Chưa hỏi câu nào.", "Nguyên tử, phân tử hay cả mẫu?", "Mẫu có đưa vào được không?", "Có được dùng hết một phần không?", "Máy có thấy chất của ta giữa những chất khác không?", "Có đủ tốt không, và giá bao nhiêu?"]
  };
  var NAME = {
    en: ["tea: how much caffeine?", "old coin: nickel or steel?", "tonic water: how much quinine?", "tap water of one house: how much iron?", "honey: is syrup from maize in it?", "crumb of plastic: which plastic?", "sea salt: how much magnesium?", "old coloured paper: what is the blue?"],
    vi: ["trà: có bao nhiêu caffeine?", "đồng xu cũ: nickel hay thép?", "nước tonic: có bao nhiêu quinine?", "nước máy của một nhà: có bao nhiêu sắt?", "mật ong: có si-rô ngô không?", "mẩu nhựa vụn: loại nhựa nào?", "muối biển: có bao nhiêu magnesium?", "giấy màu cũ: màu xanh lam là chất gì?"]
  };
  // for each sample, the question that throws out the rows 1 to 14, and 9 for a row that stays
  var OUT = [
    [1, 4, 4, 1, 1, 1, 2, 4, 5, 5, 9, 5, 1, 1], [4, 1, 1, 3, 3, 9, 1, 1, 1, 1, 1, 1, 1, 3], [1, 4, 9, 1, 1, 1, 2, 4, 5, 2, 5, 5, 1, 1], [1, 9, 1, 5, 5, 4, 1, 1, 1, 1, 1, 1, 4, 1],
    [4, 4, 4, 1, 1, 1, 4, 4, 4, 2, 4, 9, 1, 2], [4, 2, 2, 1, 1, 1, 9, 5, 2, 2, 2, 2, 1, 3], [1, 4, 1, 9, 5, 4, 1, 1, 1, 1, 1, 1, 4, 1], [1, 4, 4, 3, 3, 9, 4, 9, 3, 3, 3, 3, 2, 1]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, more) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "start") + '"' + (more || "") + ">" + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var out = OUT[v.sample - 1], left = 0, now = 0, k;
      for (k = 0; k < 14; k++) { if (out[k] > v.asked) left += 1; if (v.asked > 0 && out[k] === v.asked) now += 1; }
      return { left: left, now: now, say: v.asked === 0 ? "start" : left === 1 ? "one" : now === 0 ? "none" : left <= 3 ? "few" : "many" };
    },
    draw: function (v, m, t) {
      var g = t.lang === "vi" ? "vi" : "en", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], who = OUT[v.sample - 1], k, x, y, q, gone;
      out.push(text(16, 24, NAME[g][v.sample - 1], "start", ' font-weight="700"'));
      for (k = 1; k <= 5; k++) {
        x = 30 + 32 * (k - 1);
        out.push('<circle cx="' + x + '" cy="52" r="12" stroke-width="1.5" ' + ink("stroke", "#A16207") + (k <= v.asked ? ' fill="#A16207" fill-opacity="0.25"' : ' fill="none"') + "/>", text(x, 56.5, k, "middle"));
      }
      out.push(text(16, 86, (v.asked ? v.asked + ". " : "") + ASK[g][v.asked]));
      for (k = 0; k < 14; k++) {
        x = 16 + 224 * Math.floor(k / 7); y = 120 + 29 * (k % 7); q = who[k]; gone = q <= v.asked;
        out.push('<rect x="' + x + '" y="' + (y - 18) + '" width="204" height="25" rx="4" stroke-width="' + (gone ? 0.8 : 1.6) + '" ' + ink("stroke", gone ? "#94A3B8" : "#0F6868") + (gone ? ' fill="none"' : ' fill="#0F6868" fill-opacity="0.1"') + "/>");
        out.push(text(x + 8, y, (k + 1) + "  " + ROWS[g][k], "start", gone ? ' opacity="0.62"' : ""));
        if (gone) out.push('<path stroke-width="1.6" ' + ink("stroke", "#BE123C") + ' d="M' + (x + 6) + " " + (y + 3) + "L" + (x + 172) + " " + (y - 13) + '"/>', text(x + 190, y, q, "middle"));
      }
      return out.join("");
    },
  };
})());
