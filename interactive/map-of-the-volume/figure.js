/* I1, chapter 14: eighteen elements with three sentences each, one about the atom, one about a substance and one about the world; see figure.yaml. The still picture
   is map-of-the-volume in figs/I1/i1-14-the-ladder-again.py. */
chbFigure("map-of-the-volume", (function () {
  var W = 460, H = 236;
  var MAIN = ["H,,,,,,,He", "Li,Be,B,C,N,O,F,Ne", "Na,Mg,Al,Si,P,S,Cl,Ar", "K,Ca,Ga,Ge,As,Se,Br,Kr", "Rb,Sr,In,Sn,Sb,Te,I,Xe", "Cs,Ba,Tl,Pb,Bi,Po,At,Rn"].map(function (r) { return r.split(","); });
  // symbol, atomic number, group, the three sentences in English and in Vietnamese
  var SAID = [
    ["H", 1, 1,
      ["It has one electron and no shell below, so in water its ion always sits on another molecule.", "H₂O boils far above H₂S, because hydrogen bonds hold its molecules.", "Most of it is made from natural gas, as splitting water costs more."],
      ["Nó có một electron và không có lớp nào bên dưới, nên trong nước ion của nó luôn bám vào một phân tử khác.", "H₂O sôi cao hơn H₂S nhiều, vì liên kết hydrogen giữ các phân tử lại.", "Phần lớn được làm từ khí thiên nhiên, vì tách nước tốn kém hơn."]],
    ["Li", 3, 1,
      ["Its ion is small, so it holds its water firmly.", "In air it forms Li₂O, since small ions fit well together.", "A battery takes it, because its atom is so light."],
      ["Ion của nó nhỏ nên giữ nước quanh mình rất chặt.", "Trong không khí nó tạo Li₂O, vì các ion nhỏ xếp khít với nhau.", "Pin dùng nó vì nguyên tử của nó rất nhẹ."]],
    ["Na", 11, 1,
      ["The second electron would come out of the shell below, so its ion stops at 1+.", "NaCl dissolves, because water pulls at its ions about as hard as the crystal does.", "Rivers bring its ion to the sea and little of it leaves, so the sea is salty."],
      ["Electron thứ hai phải lấy từ lớp bên dưới, nên ion của nó dừng ở 1+.", "NaCl tan được, vì nước hút các ion mạnh gần bằng tinh thể.", "Sông mang ion của nó ra biển và ít ion rời đi, nên biển mặn."]],
    ["K", 19, 1,
      ["It has one shell more than sodium, so its outer electron is held more loosely.", "KCl dissolves in water, so a root can take K⁺ from the soil.", "It goes into fertilizer, because no other element does its work in a plant."],
      ["Nó có nhiều hơn sodium một lớp, nên electron ngoài cùng được giữ lỏng hơn.", "KCl tan trong nước, nên rễ cây lấy được K⁺ từ đất.", "Nó có trong phân bón, vì không nguyên tố nào khác làm thay việc của nó trong cây."]],
    ["Mg", 12, 2,
      ["Two electrons are cheap and the third lies a shell deeper, so it stands at +2.", "MgO melts far above NaCl, because its ions have double charges.", "Every green leaf needs it, since an Mg²⁺ ion sits in the middle of chlorophyll."],
      ["Hai electron đầu dễ lấy còn electron thứ ba nằm sâu hơn một lớp, nên nó ở mức +2.", "MgO nóng chảy cao hơn NaCl nhiều, vì các ion của nó mang điện tích đôi.", "Lá xanh nào cũng cần nó, vì giữa phân tử diệp lục có một ion Mg²⁺."]],
    ["Ca", 20, 2,
      ["Its ion is larger than Mg²⁺, so more neighbours find room round it.", "CaCO₃ stays solid in water, because ions with two charges hold each other firmly.", "Bones and shells are built with it, since these salts hardly dissolve."],
      ["Ion của nó lớn hơn Mg²⁺, nên có chỗ cho nhiều nguyên tử lân cận hơn.", "CaCO₃ vẫn là chất rắn trong nước, vì các ion mang hai điện tích giữ nhau chặt.", "Xương và vỏ sò được xây bằng nó, vì các muối này hầu như không tan."]],
    ["B", 5, 13,
      ["Three outer electrons make three bonds, so it is one pair short of eight.", "BF₃ takes a pair from NH₃, because it has room for one.", "It goes into glass for the oven, as such glass grows little when it gets hot."],
      ["Ba electron ngoài cùng tạo ba liên kết, nên nó còn thiếu một cặp để đủ tám.", "BF₃ nhận một cặp electron của NH₃, vì nó còn chỗ cho một cặp.", "Nó có trong thuỷ tinh dùng cho lò nướng, vì loại này nở rất ít khi nóng."]],
    ["Al", 13, 13,
      ["Its ion is small and has three charges, so it pulls hard on the water around it.", "Al₂O₃ covers the metal like a skin, so the air cannot reach the rest.", "Oxygen holds on to it firmly, so making the metal takes much electricity."],
      ["Ion của nó nhỏ và mang ba điện tích, nên hút mạnh nước xung quanh.", "Al₂O₃ phủ kim loại như một lớp da, nên không khí không chạm tới phần còn lại.", "Oxygen giữ nó rất chặt, nên sản xuất kim loại này tốn nhiều điện."]],
    ["Ga", 31, 13,
      ["Ten d electrons shield its nucleus badly, so it is hardly larger than aluminium.", "With some indium, GaN gives blue light, because the gap between its bands is wide.", "Nobody mines it for itself, so its amount follows that of aluminium."],
      ["Mười electron d chắn hạt nhân kém, nên nó hầu như không lớn hơn aluminium.", "Có thêm một ít indium, GaN phát ánh sáng lam, vì khoảng cách giữa các dải năng lượng của nó rộng.", "Không ai khai thác riêng nó, nên sản lượng của nó đi theo aluminium."]],
    ["C", 6, 14,
      ["It is small and has four outer electrons, so its atoms bind well to each other.", "CO₂ is a gas, since two double bonds use up all that its carbon atom has.", "Graphite is one side of the battery, because lithium fits between its layers."],
      ["Nó nhỏ và có bốn electron ngoài cùng, nên các nguyên tử của nó liên kết tốt với nhau.", "CO₂ là chất khí, vì hai liên kết đôi đã dùng hết khả năng của nguyên tử carbon.", "Graphite là một phía của pin, vì lithium nằm vừa giữa các lớp."]],
    ["Si", 14, 14,
      ["It is larger than carbon, so a second bond with oxygen is weak.", "SiO₂ is a solid, since each atom makes four single bonds.", "It holds oxygen firmly, so it stayed in the rock: a quarter of the crust is silicon."],
      ["Nó lớn hơn carbon, nên liên kết thứ hai với oxygen yếu.", "SiO₂ là chất rắn, vì mỗi nguyên tử tạo bốn liên kết đơn.", "Nó giữ oxygen rất chặt, nên nó ở lại trong đá: một phần tư vỏ Trái Đất là silicon."]],
    ["Pb", 82, 14,
      ["Its 6s pair is held firmly, so lead mostly stops at +2.", "PbO₂ takes electrons readily, because +4 lies high on the map.", "It harms the brain, so it is no longer put into the petrol for cars."],
      ["Cặp electron 6s được giữ chặt, nên lead thường dừng ở +2.", "PbO₂ dễ nhận electron, vì mức +4 nằm cao trên bản đồ.", "Nó gây hại cho não, nên người ta không còn pha nó vào xăng ô tô."]],
    ["N", 7, 15,
      ["It is small, so its triple bond is stronger than three single bonds.", "N₂ hardly reacts, because this bond has to open first.", "Plants cannot open N₂, so factories make ammonia for the fields."],
      ["Nó nhỏ, nên liên kết ba của nó bền hơn ba liên kết đơn.", "N₂ hầu như không phản ứng, vì trước hết phải mở liên kết này.", "Cây không mở được N₂, nên nhà máy làm ammonia cho đồng ruộng."]],
    ["P", 15, 15,
      ["It is larger than nitrogen, so single bonds suit it better than a triple bond.", "In PF₅ it has five neighbours, because there is room for them.", "It has no common gas, so its road leads one way to the sea."],
      ["Nó lớn hơn nitrogen, nên liên kết đơn hợp với nó hơn liên kết ba.", "Trong PF₅ nó có năm nguyên tử lân cận, vì có đủ chỗ cho chúng.", "Nó không có hợp chất khí phổ biến, nên đường đi của nó chỉ một chiều ra biển."]],
    ["S", 16, 16,
      ["It has six outer electrons, so it goes from −2 up to +6.", "H₂SO₄ is a strong acid, since two of its oxygens carry no hydrogen.", "It has to come out of oil and gas, so the amount does not follow what people ask for."],
      ["Nó có sáu electron ngoài cùng, nên đi từ −2 lên đến +6.", "H₂SO₄ là acid mạnh, vì hai oxygen của nó không mang hydrogen.", "Nó phải được tách khỏi dầu và khí, nên lượng có được không tuỳ vào nhu cầu."]],
    ["Cl", 17, 17,
      ["One electron is missing in its shell, so Cl⁻ forms easily.", "HClO₄ is stronger than HClO, as its charge is spread wider.", "Its ion fits into few crystals, so it stays long in the sea."],
      ["Lớp ngoài của nó thiếu một electron, nên Cl⁻ dễ tạo thành.", "HClO₄ mạnh hơn HClO, vì điện tích được trải ra rộng hơn.", "Ion của nó ít hợp với tinh thể nào, nên ở lại lâu trong biển."]],
    ["I", 53, 17,
      ["It is large, so its outer electrons are held loosely and its molecule takes visible light.", "In KIO₃ it stands at +5, so it stays in the salt when the packet gets damp.", "The gland in the neck needs it, so a trace goes into salt."],
      ["Nó lớn, nên electron ngoài cùng được giữ lỏng và phân tử của nó hấp thụ ánh sáng nhìn thấy.", "Trong KIO₃ nó ở mức +5, nên vẫn ở lại trong muối khi gói muối bị ẩm.", "Tuyến ở cổ cần nó, nên người ta cho một lượng rất nhỏ vào muối."]],
    ["Xe", 54, 18,
      ["Its outer electrons lie far from the nucleus, so a strong partner can pull at them.", "XeF₄ is flat, because two lone pairs stand above and below.", "The air holds less than one part in ten million of it, so it is dear."],
      ["Electron ngoài cùng của nó ở xa hạt nhân, nên một chất đủ mạnh có thể hút chúng.", "XeF₄ phẳng, vì hai cặp electron tự do nằm ở trên và dưới.", "Trong không khí nó chiếm chưa đến một phần mười triệu, nên nó đắt."]]];
  function text(c, x, y, s, a, size) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '"' + (size ? ' style="font-size:' + size + 'px"' : "") + ">" + s + "</text>"; }
  function rows(s, most) {
    var out = [""];
    s.split(" ").forEach(function (w) {
      var last = out[out.length - 1];
      if (last && last.length + 1 + w.length > most) out.push(w); else out[out.length - 1] = last ? last + " " + w : w;
    });
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var d = SAID[v.pick - 1]; return { number: d[1], group: d[2], say: "read" }; },
    draw: function (v, m, t) {
      var d = SAID[v.pick - 1], vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], y = 22;
      MAIN.forEach(function (r, j) { r.forEach(function (s, i) {
        if (!s) return;
        var x = 8 + 21 * i + (i > 1 ? 6 : 0), top = 46 + 24 * j, ours = SAID.some(function (e) { return e[0] === s; }), here = s === d[0];
        out.push('<rect x="' + x + '" y="' + top + '" width="21" height="24" fill="' + (here ? "#0F6868" : "#1D4ED8") + '" fill-opacity="' + (here ? 0.5 : ours ? 0.14 : 0) + '" stroke="#6B7280" stroke-width="' + (here ? 2 : 0.7) + '"/>');
        out.push(text(ours ? "num" : "lab", x + 10.5, top + 16, s, "middle", 11));
      }); });
      out.push(text("num", 96, 28, d[0], "middle", 20));
      d[vi ? 4 : 3].forEach(function (s, k) {
        out.push(text("lab", 196, y, (vi ? ["nguyên tử", "một chất", "thế giới"] : ["the atom", "a substance", "the world"])[k], "start", 11));
        rows(s, 41).forEach(function (r, i) { out.push(text("num", 196, y + 16 + 15 * i, r, "start", 12)); });
        y += 74;
      });
      return out.join("");
    },
  };
})());
