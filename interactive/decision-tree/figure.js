/* O3, chapter 1: three questions to four models of one reaction. Each answer leaves some of the letters A1, A2, B and C. Nothing can be typed in, and the figure
   knows no other reaction. The still twin is figs/O3/o3-01-decision-tree.py. */
chbFigure("decision-tree", (function () {
  var W = 480, H = 292, NAMES = ["A1", "A2", "B", "C"], INKS = ["#4C5FA8", "#4C5FA8", "#8A6A2B", "#6B4E8A"], RED = "#BE123C";
  // LEAVES[question][answer - 1]: 1 for each model that agrees; answer 1 is yes and 2 is no
  var LEAVES = [[[1, 1, 0, 1], [0, 0, 1, 0]], [[1, 1, 1, 0], [0, 0, 0, 1]], [[1, 0, 0, 0], [1, 1, 1, 1]]];
  var EN = [["Mark beside the ethyl group:", "is it in the alcohol at the end?"], ["An ester without an H beside its C=O:", "is it cut too?"], ["Mark in the C=O: has the ester", "that is left over lost a part of it?"]];
  var VI = [["Đánh dấu cạnh nhóm ethyl:", "cuối cùng dấu có ở alcohol không?"], ["Ester không có H cạnh C=O:", "có bị cắt không?"], ["Đánh dấu ở C=O: ester còn lại", "có mất một phần dấu không?"]];
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, at, hex) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = [v.ethyl, v.cousin, v.leftover], live = NAMES.map(function (n, i) {
        return a.every(function (q, k) { return q === 0 || LEAVES[k][q - 1][i]; }) ? 1 : 0;
      }), count = live[0] + live[1] + live[2] + live[3], asked = a.filter(function (q) { return q > 0; }).length;
      return { live: live, count: count, asked: asked, say: asked === 0 ? "start" : count === 0 ? "nobody" : count === 1 ? "single" : "several" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", ask = vi ? VI : EN, word = vi ? ["chưa hỏi", "có", "không"] : ["not asked", "yes", "no"], a = [v.ethyl, v.cousin, v.leftover];
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      ask.forEach(function (q, k) {
        var y = 10 + 62 * k;
        out.push('<rect x="10" y="' + y + '" width="330" height="50" rx="6" fill="none" stroke-width="' + (a[k] ? 2 : 1) + '" ' + ink("stroke", "#6B7280") + "/>");
        out.push(text(22, y + 21, q[0], "start"), text(22, y + 39, q[1], "start"), text(410, y + 30, word[a[k]], "middle", a[k] ? "#0F6868" : "#6B7280"));
      });
      NAMES.forEach(function (n, i) {
        var x = 64 + 108 * i, y = 240;
        out.push('<circle cx="' + x + '" cy="' + y + '" r="20" stroke-width="2.2"' + (m.live[i] ? ' fill="' + INKS[i] + '" fill-opacity="0.25"' : ' fill="none" stroke-dasharray="4 4"') + " " + ink("stroke", m.live[i] ? INKS[i] : "#6B7280") + "/>");
        out.push(text(x + 27, y + 5, n, "start", m.live[i] ? INKS[i] : "#6B7280"));
        if (!m.live[i]) out.push('<path fill="none" stroke-width="2.6" d="M' + (x - 16) + " " + (y - 16) + "l32 32m0 -32l-32 32" + '" ' + ink("stroke", RED) + "/>");
      });
      out.push(text(W / 2, 286, vi ? "dấu gạch chéo: đã bị loại" : "a cross: ruled out", "middle", "#6B7280"));
      return out.join("");
    },
  };
})());
