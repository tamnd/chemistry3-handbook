---
title: Nâng một proton
source: content/B2-metabolism-and-bioenergetics/10-the-respiratory-chain/03-lift-a-proton.md
source_hash: 81b201d7
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cái bơm phải làm gì {#sec:rsp-pump}

Một cú rơi 0,39 V đáng giá 75 kJ/mol. Nếu không ai dùng, nó trở thành nhiệt, như trong ngọn lửa. Chuỗi hô hấp thì dùng nó. Các cỗ máy của chuỗi đưa H⁺ xuyên qua tường, từ bên trong ra bên ngoài, *ngược lại* đám đông đã đứng sẵn ở đó.

::: definition def:rsp-proton-pump (Bơm proton) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Bơm proton** là một cỗ máy trong màng, nhận H⁺ ở một phía và thả H⁺ ra ở phía kia, ngược với khuynh hướng chảy về của H⁺. Nó cần một quá trình trả giá cho việc ấy. Trong chuỗi hô hấp, bên trả giá là các electron rơi đến một thế cao hơn. Trong chiếc lá, ánh sáng trả, và trong những cái bơm khác, ATP trả.
:::

Làm một cái bơm như thế bằng cách nào? Hãy nghĩ đến một cái âu thuyền trên kênh, có hai cánh cổng. Con thuyền đi vào ở dưới, cổng dưới đóng, nước dâng lên, rồi cổng trên mở. Người giữ âu không bao giờ được phạm luật nào? *Không bao giờ mở hai cổng cùng lúc!* Nếu mở, cả nước ở khúc kênh trên chảy hết xuống, và chẳng con thuyền nào đi được đâu.

::: figure fig:rsp-three-things {fig=b2-10-three-things-a-pump-does width=1}
Việc của một cái bơm: nhận ở một phía, chuyển, thả ở phía kia. Chỗ dành cho H⁺ không bao giờ mở ra cả hai phía.
:::

Bơm proton cũng có ba nhiệm vụ như thế (@fig:rsp-three-things).

1. **Nhận ở bên trong.** Một nhóm trong protein phải giữ chắc H⁺, dù trong nước có ít H⁺. Nói theo B1, lúc này nó cần một $pK_\mathrm{a}$ cao.
2. **Chuyển.** Lối thông với bên trong đóng lại, và lối thông với bên ngoài mở ra.
3. **Thả ở bên ngoài.** Cũng nhóm ấy giờ phải giữ H⁺ *lỏng lẻo*, dù ở đó có nhiều H⁺ đang chờ. $pK_\mathrm{a}$ của nó phải thấp hơn trước.

Cú rơi của một electron phải đẩy được sự thay đổi giữa 2 và 3. Electron là một điện tích. Khi nó đến gần, nhóm bên cạnh giữ H⁺ của mình chắc hơn, và khi nó đi, nhóm ấy giữ kém chắc hơn. Bạn đã biết điều này từ các amino acid: một điện tích ở cạnh một nhóm làm $pK_\mathrm{a}$ của nhóm ấy dời đi. Vậy một electron nhảy qua có thể kéo theo một proton, nếu các cổng đóng đúng lúc.

## Hai cách làm {#sec:rsp-two-ways}

Chuỗi có hai câu trả lời, và chúng ít giống nhau. @fig:rsp-two-ways đặt chúng cạnh nhau.

::: figure fig:rsp-two-ways {fig=b2-10-two-ways-to-lift width=1}
Bên trái, một chất mang nhận H⁺ ở một phía và cho đi ở phía kia. Bên phải, một protein đổi hình dạng quanh một H⁺.
:::

**Một chất mang chở nó sang.** Hãy nhớ lại việc Q làm. Nó nhận hai H⁺ cùng với hai electron, và thả chúng ra khi cho electron đi, @eq:rsp-q. Bây giờ hãy để một cỗ máy làm đầy Q ở gần mặt *trong* của tường, và để một cỗ máy khác làm rỗng $\ce{QH2}$ ở gần mặt *ngoài*. Khi ấy mỗi vòng đưa hai H⁺ sang bên kia, và chẳng cần cánh cổng nào. Cả nghệ thuật nằm ở *chỗ đứng*.

**Một protein đổi hình dạng.** Phức hệ I và Phức hệ IV làm theo cách này. Trong Phức hệ I, electron chạy dọc một cánh tay dài đứng trong căn phòng bên trong. H⁺ thì đi qua cánh tay kia, cánh tay nằm trong tường.

::: figure fig:rsp-long-arm {fig=b2-10-long-arm width=1}
Cánh tay của Phức hệ I đứng trong chất nền, vẽ thành sợi chỉ qua 3480 amino acid (6ZK9, từ cừu). Trong đó có flavin và các cụm. Các con số là những bước nhảy tính bằng Å, từ mép đến mép. Cánh tay nằm trong tường không có trong tệp này.
:::

@fig:rsp-long-arm là số đo, không phải số tự đặt ra [@kampjut2020]. Từ flavin đến cụm thứ bảy có bảy bước nhảy: 5,8; 10,7; 10,2; 8,3; 13,3; 9,1 và 10,2 Å. Bước nào cũng ngắn hơn 14 Å, giới hạn của một bước nhảy như thế [@martinmatyushov2017]. Còn một cụm thứ tám ở phía bên kia của flavin, cách 11,8 Å, và nó không nằm trên đường đi.

Vậy giá trị của cú rơi được thả ra ở đâu? Các cụm đứng ở khoảng −250 mV, và chỉ cụm cuối cùng đứng ở −150 mV. Rồi đến Q. Vậy cú rơi lớn nằm ở cuối, khi Q nhận electron [@kampjut2022]. Những chỗ bơm thì nằm trong tường, cách đó đến 200 Å! Phải có thứ gì đó truyền cú đẩy qua quãng đường này. Phần lớn các nhóm nghiên cứu nghĩ rằng protein mở ra rồi khép lại, và các điện tích trong một dãy dài dời từ chỗ này sang chỗ kế tiếp. Chi tiết của việc ấy thì người ta vẫn còn tranh luận.

::: remark rem:rsp-open-question (Chỗ mà cuốn sách phải dừng lại)
Với Phức hệ IV có hai đề xuất, và người ta đã tranh cãi về chúng 30 năm nay. Chúng khác nhau ở con đường mà H⁺ được bơm đi qua protein. Một bài tổng quan năm 2023 nói rằng vấn đề này đang được tranh luận gay gắt [@shimada2023]. Vì vậy chúng tôi cho bạn biết cái gì đi vào và cái gì đi ra, vì điều đó đã đo được. Chúng tôi không vẽ một cơ chế như thể người ta đã biết nó.
:::

## Hai vòng của Q {#sec:rsp-q-round}

Phức hệ III có một phiên bản khéo léo của cách thứ nhất. Nó có *hai* chỗ cho Q, một chỗ gần mặt ngoài và một chỗ gần mặt trong. Và nó làm một việc lạ với hai electron của $\ce{QH2}$: nó cho chúng đi hai hướng khác nhau.

::: figure fig:rsp-q-goes-round {fig=b2-10-q-goes-round width=1 interactive=q-goes-round}
Hai vòng của Q ở Phức hệ III. Ở mỗi vòng, một $\ce{QH2}$ cho hai H⁺ ra bên ngoài, một electron cho cytochrome *c*, và một electron quay lại xuyên qua tường. Trên trang web, bạn đi qua từng bước, và phép đếm nằm ngay bên cạnh.
:::

*Vòng thứ nhất.* Một $\ce{QH2}$ đến chỗ ở phía ngoài. Nó thả hai H⁺ ra bên ngoài. Một electron rơi xuống một cytochrome *c*. Electron kia băng qua tường đến chỗ ở phía trong, qua hai haem. Ở đó, một Q rỗng nhận lấy nó rồi chờ, đầy một nửa.

*Vòng thứ hai.* Một $\ce{QH2}$ khác đến chỗ ở phía ngoài và làm y như thế. Lại có hai H⁺ đi ra, và một electron đến một cytochrome *c* thứ hai. Electron kia cũng băng qua tường. Q đang chờ giờ có hai electron. Nó nhận hai H⁺ *từ bên trong* và lại trở thành một $\ce{QH2}$ đầy.

Bây giờ hãy cộng lại. Hai $\ce{QH2}$ đã đi vào và một đã trở về. Vậy trong tổng chỉ còn một:

$$ \ce{QH2} + 2\,\text{cyt}\,c\,(\ce{Fe^3+}) + 2\,\ce{H+}_\text{trong} \longrightarrow \ce{Q} + 2\,\text{cyt}\,c\,(\ce{Fe^2+}) + 4\,\ce{H+}_\text{ngoài} . $$ {#eq:rsp-three}

Bốn H⁺ ở bên ngoài cho một $\ce{QH2}$! Không có vòng thứ hai thì chỉ có hai [@wikipediaoxphos2026]. Mẹo này bắt một electron đi đường vòng, và nó làm phần thu hoạch tăng gấp đôi.

## Mười cho một {#sec:rsp-ten}

Mỗi cỗ máy có phép đếm của mình, luôn tính cho hai electron.

::: figure fig:rsp-ten-protons {fig=b2-10-ten-protons width=1}
Các proton cho một cặp electron. Một cột đếm số H⁺ hiện ra ở bên ngoài, cột kia đếm số điện tích đi qua tường.
:::

- Phức hệ I: bốn.
- Phức hệ III: bốn.
- Phức hệ IV: hai.
- Phức hệ II: không có. Cú rơi 7,7 kJ/mol của nó không trả nổi cho H⁺ nào.

Tổng cộng là mười cho mỗi NADH. Một cặp đi vào từ succinate thì không qua Phức hệ I, nên nó được sáu. Những con số này là số đo, và là những số mà phần lớn các bài tổng quan ngày nay dùng [@wikipediaoxphos2026]. Sổ sách của cả chuỗi là

$$ \ce{NADH} + \ce{H+} + \tfrac{1}{2}\,\ce{O2} + 10\,\ce{H+}_\text{trong} \longrightarrow \ce{NAD+} + \ce{H2O} + 10\,\ce{H+}_\text{ngoài} . $$ {#eq:rsp-books}

::: figure fig:rsp-map {fig=b2-10-map-chain width=1}
Tấm bản đồ của tập này, có các con phố của chương này. Mười H⁺ đứng ở bên ngoài cho mỗi NADH.
:::

## Có trả nổi không? {#sec:rsp-can-it-pay}

::: example ex:rsp-can-it-lift (Mỗi cú rơi có nâng nổi các proton của mình không?)
Trong một ti thể đang làm việc, đưa một mol H⁺ ra ngoài tốn khoảng 17,4 kJ. (Chương 11 giải thích con số này. Hôm nay hãy cứ nhận nó như một số cho sẵn.) Mỗi cú rơi trong ba cú rơi có trả nổi cho các H⁺ của mình không?

*Lời giải.* Chia mỗi giá trị cho 17,4 kJ/mol.

| Cỗ máy | Giá trị | Trả được cho | H⁺ hiện ra ở bên ngoài |
| --- | ---: | ---: | ---: |
| Phức hệ I | 75,3 kJ/mol | 4,3 | 4 |
| Phức hệ III | 34,7 kJ/mol | 2,0 | **4?** |
| Phức hệ IV | 110,0 kJ/mol | 6,3 | 2 |

Phức hệ III trả được cho hai mà giao ra bốn. Đó có phải là quà tặng không?

*Kiểm tra.* Không. Số 17,4 kJ chủ yếu là cái giá để đưa một *điện tích* xuyên qua tường. Vậy hãy đếm điện tích, đừng đếm H⁺. Ở Phức hệ III, bốn H⁺ hiện ra ở bên ngoài. Nhưng hai trong số đó ra từ $\ce{QH2}$, và hai *electron* của chúng thì đi vào trong, xuyên qua tường. Hai electron đi vào đáng giá bằng hai điện tích đi ra. Vậy số điện tích đi qua không phải là bốn, mà là hai. Ở Phức hệ IV thì ngược lại. Hai H⁺ đi ra. Thêm vào đó, hai electron đến từ phía ngoài và gặp hai H⁺ từ phía trong. Vậy có bốn điện tích đi qua.

| Cỗ máy | Điện tích | Cái giá | Còn dư |
| --- | ---: | ---: | ---: |
| Phức hệ I | 4 | 69,6 kJ/mol | 5,7 kJ/mol |
| Phức hệ III | 2 | 34,8 kJ/mol | khoảng 0 |
| Phức hệ IV | 4 | 69,6 kJ/mol | 40,4 kJ/mol |
| tất cả | 10 | 174 kJ/mol | 46 kJ/mol |

Bây giờ thì dòng nào cũng trả nổi.
:::

Hãy nhìn cột cuối. Phức hệ I và III làm việc sát điểm cân bằng. Chúng gần như chạy ngược được, và Phức hệ I chạy ngược thật khi có ai đẩy đủ mạnh [@kampjut2022]. Phức hệ IV còn dư 40 kJ/mol. Vì vậy nó chỉ chạy một chiều, và nó kéo cả chuỗi theo mình. Nếu được dựng một cái chuỗi, bạn có đặt phần hao phí ở cuối không?

::: example ex:rsp-ten-protons (Bức tường giữ được gì)
Trong giá trị của NADH, phần nằm lại trong mười H⁺ lớn chừng nào? Và với succinate thì lớn chừng nào?

*Lời giải.* Với NADH, đó là $10 \times 17{,}4 = 174$ trên 220 kJ/mol, tức là 79 phần trăm. Từ succinate đến oxygen, cú rơi là $0{,}82 - 0{,}03 = 0{,}79$ V, hay 152 kJ/mol. Sáu H⁺ giữ 104 kJ/mol, tức là 69 phần trăm.

*Kiểm tra.* Phần còn lại, 46 và 48 kJ/mol, trở thành nhiệt. Hai con số gần bằng nhau. Bạn nên chờ đợi đúng điều đó: chỗ hao phí nằm ở Phức hệ IV, và cả hai con đường đều đi qua nó. Succinate còn có 7,7 kJ/mol ở Phức hệ II mà không nâng được gì, và đổi lại nó tránh được khoản hao 5,7 kJ/mol ở Phức hệ I.
:::

Ở đây cần một lời nhắc. Các cú rơi là giá trị chuẩn, còn 17,4 kJ là giá trị của một ti thể đang làm việc. Chúng tôi đã đặt cả hai vào một phép tính. Nó cho thấy độ lớn của các thứ, và không cho thấy gì hơn. Trong tế bào, các bậc thang dời chỗ (@sec:nad-real-potential).

::: check chk:rsp-pumps
@fig:rsp-check-pumps có bốn cái bơm mà ai đó đã vẽ.

1. Cái nào trong số đó bơm được?
2. Cái có hai cổng đều mở thì làm gì?
3. Một cái bơm đang chạy tốt, rồi electron ngừng đến. Các cổng của nó nên làm gì?
:::

::: figure fig:rsp-check-pumps {fig=b2-10-check-pumps width=1}
Dành cho @chk:rsp-pumps. Bốn hình vẽ của một cái bơm. H⁺ chen chúc ở bên ngoài, phía trên.
:::
