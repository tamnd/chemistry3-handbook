---
title: Bốn electron cho oxygen
source: content/B2-metabolism-and-bioenergetics/10-the-respiratory-chain/04-four-electrons-for-oxygen.md
source_hash: 5b85b475
translator: agent:vi-2026-12
reviewed_by: ""
---

## Vị khách khó chiều {#sec:rsp-slow-start}

Không khí đầy oxygen, vậy mà sách trên giá của bạn không cháy. Đúng là oxygen nhận electron: +0,82 V là bậc thấp nhất trên cái thang của chúng ta. Nhưng nó nhận chúng như thế nào? Hãy xem sổ sách của đoạn đường này, chia làm hai nửa.

$$ \ce{O2 + 2 e- + 2 H+ -> H2O2}, \qquad E^{\circ\prime} = +\qty{0.30}{}\ \mathrm{V} $$ {#eq:rsp-peroxide}

$$ \ce{H2O2 + 2 e- + 2 H+ -> 2 H2O}, \qquad E^{\circ\prime} = +\qty{1.34}{}\ \mathrm{V} $$ {#eq:rsp-peroxide-water}

Giá trị thứ nhất có trong bảng của chúng tôi [@wikipediahalfreactions2026]. Còn giá trị thứ hai ở đâu ra? Bạn tính được nó. Bốn electron ở 0,82 V phải đáng giá bằng hai electron ở 0,30 V cộng với hai electron nữa ở $x$. Vậy $4 \times 0{,}82 = 2 \times 0{,}30 + 2x$, và $x = 1{,}34$ V.

::: example ex:rsp-two-halves (Nửa nghèo và nửa giàu)
Cytochrome *c* đứng ở +0,25 V. Bốn electron đáng giá bao nhiêu, tính từng cặp một?

*Lời giải.* Cặp thứ nhất rơi $0{,}30 - 0{,}25 = 0{,}05$ V. Nó đáng giá $2 \times 96{,}485 \times 0{,}05 = 9{,}6$ kJ cho một mol $\ce{O2}$. Cặp thứ hai rơi $1{,}34 - 0{,}25 = 1{,}09$ V và đáng giá 210 kJ.

*Kiểm tra.* Tổng là 220 kJ cho một mol $\ce{O2}$. Bốn electron trong một lần cho $4 \times 96{,}485 \times 0{,}57 = 220$ kJ. Khớp. (Đây cũng là con số cho hai electron từ NADH đến oxygen. Đó là ngẫu nhiên: số electron gấp đôi, cú rơi bằng một nửa.)
:::

Vậy gần như toàn bộ giá trị nằm ở nửa *thứ hai*. Một cỗ máy buông ra sau hai electron sẽ vứt đi 210 trong 220 kJ. Và electron đầu tiên thì còn tệ hơn nữa: đặt một electron duy nhất lên $\ce{O2}$ là phải lên dốc [@shimada2023]. Oxygen là vị khách từ chối miếng đầu tiên rồi ăn sạch cả bàn.

Nhân đây, đó chính là lí do vì sao sách của bạn không cháy. Bắt đầu thì khó. Phần lớn các chất có electron đi thành cặp, và một electron lẻ loi chẳng được ai đón.

## Cái túi đóng kín {#sec:rsp-closed-pocket}

Nếu *bạn* là cỗ máy, bạn sẽ làm gì? Bạn gom đủ mọi thứ trước đã. Bạn chỉ cho $\ce{O2}$ vào khi có đủ electron sẵn sàng, rồi trao chúng cùng một lúc.

Phức hệ IV có bốn chỗ cho electron: một cặp nguyên tử đồng dùng chung một electron, một haem thứ nhất, một haem thứ hai, và một nguyên tử đồng đơn lẻ ở bên cạnh nó. Mỗi chỗ giữ một electron [@shimada2023]. Khác với cytochrome *c*, haem thứ hai có một chỗ ngồi trống. Nguyên tử sắt của nó và nguyên tử đồng đơn lẻ nhìn vào nhau, cách nhau 4,99 Å [@tsukihara2003]. Giữa chúng là cái túi.

::: figure fig:rsp-four-at-once {fig=b2-10-four-at-once width=1}
Cái túi của Phức hệ IV, kèm sổ sách. Hai electron đã sẵn sàng khi $\ce{O2}$ vào, và bốn electron được trao gần như cùng một lúc. Rồi các chỗ rỗng được làm đầy lại, lần lượt từng chỗ. Hình cho biết electron nào ở đâu, không cho biết các nguyên tử chuyển động thế nào.
:::

@fig:rsp-four-at-once có cả vòng trong ba bức hình.

1. **Sẵn sàng.** Nguyên tử sắt và nguyên tử đồng của túi đều đầy. Đến lúc này $\ce{O2}$ mới gắn vào.
2. **Đã trao.** Ở trạng thái kế tiếp mà người ta nhìn thấy, giữa hai nguyên tử oxygen không còn liên kết nào. $\ce{O2}$ đã nhận đủ bốn electron. Sắt cho hai và đồng cho một. Electron thứ tư có lẽ đến từ một amino acid của túi, một tyrosine, nhưng bài tổng quan nói rằng điều này chưa được chứng minh [@shimada2023].
3. **Làm đầy lại.** Bốn cytochrome *c* lần lượt đến. Mỗi phân tử mang theo một electron. Cứ mỗi phân tử, một H⁺ đi từ bên trong đến túi, và một H⁺ khác được bơm ra ngoài. Hai phân tử nước rời đi.

Bạn có thấy cái khéo không? $\ce{O2}$ thấy bốn electron trong một lần. Cytochrome *c* thấy một cỗ máy nhận từng electron một. Cái túi phiên dịch giữa hai bên, như một flavin phiên dịch giữa hai và một (@sec:nad-flavin).

Sổ sách của cỗ máy này là

$$ 4\,\text{cyt}\,c\,(\ce{Fe^2+}) + \ce{O2} + 8\,\ce{H+}_\text{trong} \longrightarrow 4\,\text{cyt}\,c\,(\ce{Fe^3+}) + 2\,\ce{H2O} + 4\,\ce{H+}_\text{ngoài} . $$ {#eq:rsp-four}

Trong tám H⁺ từ bên trong, bốn H⁺ kết thúc trong nước và bốn H⁺ đi xuyên qua tường [@wikipediaoxidase2026].

## Một electron đến quá sớm {#sec:rsp-superoxide}

Nếu một electron đi lạc thì sao? Con đường dài, và trên đường có nhiều chất mang đang có đúng một electron để cho. Thỉnh thoảng một $\ce{O2}$ va phải một chất mang như thế ở sai chỗ, và một electron nhảy sang:

$$ \ce{O2 + e- -> O2^{.-}} . $$

Chất tạo thành có một cái tên cũ, *superoxide*. Bạn đã gặp nó trong một muối (@def:alm-superoxide). Nó có một electron không có bạn, nên nó là một gốc tự do (@def:rad-radical). Từ này là từ của hoá học, không phải tiếng chuông báo động. Nó cho biết người ta đếm các electron như thế nào.

::: figure fig:rsp-one-too-early {fig=b2-10-one-electron-too-early width=1}
Một electron ở sai chỗ, và hai enzyme dọn dẹp. Việc này không cần chất mang nào: hai phân tử cùng loại chia nhau electron của chúng.
:::

Tế bào có hai enzyme cho trường hợp này (@fig:rsp-one-too-early). *Superoxide dismutase* để hai superoxide tự giải quyết với nhau [@wikipediasod2026]:

$$ \ce{2 O2^{.-} + 2 H+ -> O2 + H2O2} . $$

*Catalase* làm y như thế với peroxide [@wikipediacatalase2026]:

$$ \ce{2 H2O2 -> 2 H2O + O2} . $$

Không ai lấy được công từ việc này. Các electron đã rơi mà không qua các cỗ máy, và giá trị của chúng thành nhiệt.

### Một con số đi hoang {#sec:rsp-runaway-number}

Chuyện này xảy ra thường đến mức nào? Suốt nhiều năm, người ta đọc thấy câu: "Một đến hai phần trăm oxygen mà bạn hít vào trở thành superoxide." Con số ấy có nguồn. Nó được đo trên ti thể ở ngoài tế bào, trong những điều kiện đặc biệt làm ra nhiều superoxide. Nó chưa bao giờ dành cho một cơ thể sống. Dẫu vậy, nó cứ đi từ bài báo này sang bài báo kia. Một bài tổng quan năm 2009 nói thẳng điều đó, và đưa ra những giá trị khác: 0,12 và 0,15 phần trăm cho ti thể ở ngoài tế bào với các nhiên liệu thông thường [@murphy2009].

Vậy các số nhỏ ấy có đúng với bạn không? Không! Đó cũng là ti thể trong một cái cốc. Bài tổng quan dạy ta một điều khác. Một con số thuộc về một thí nghiệm, và đi xa mà thiếu thí nghiệm ấy thì nó không còn đáng tin. Còn trong một người sống thì là bao nhiêu, không ai nói chắc được.

::: check chk:rsp-oxygen
@fig:rsp-check-oxygen có năm dòng sổ sách của oxygen. Nguyên tử, electron và điện tích phải khớp nhau ở hai bên.

1. Dòng nào không khớp?
2. Trong dòng ấy thiếu cái gì?
3. Dòng nào là việc của Phức hệ IV?
:::

::: figure fig:rsp-check-oxygen {fig=b2-10-check-oxygen width=1}
Dành cho @chk:rsp-oxygen. Một trong năm dòng không khớp.
:::
