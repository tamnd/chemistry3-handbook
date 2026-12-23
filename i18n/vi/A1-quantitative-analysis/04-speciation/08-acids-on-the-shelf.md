---
title: Những acid trên kệ
source: content/A1-quantitative-analysis/04-speciation/08-acids-on-the-shelf.md
source_hash: 6ec435b7
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một con số và một hằng số {#sec:spc-shelf-question}

Năm 2007, cơ quan quản lí thực phẩm của Hoa Kỳ công bố một danh sách dài ghi pH của các thực phẩm [@fda2007]. Sau phần lớn các mục là một khoảng, vì quả chanh này không giống quả chanh kia. Bạn đã có hằng số của các acid. *Ở thực phẩm nào thì acid vẫn đúng như cái tên trên nhãn, và ở thực phẩm nào thì dạng thứ hai đã chiếm ưu thế?*

Bạn cần một cây bút chì và một máy tính bỏ túi. Không ai phải mở một cái chai nào.

::: lab lab:spc-acids-on-the-shelf (Những acid trên kệ) {kind=data data=food-ph-2007}

Cột thứ ba nêu một acid mà thực phẩm ấy được biết đến nhờ có nó [@wikipediacitricacid2026; @wikipediamalicacid2026; @wikipediatartaric2026; @wikipediasoftdrink2026]. Phần lớn thực phẩm có hơn một acid, nên đây là một mô hình của thực phẩm. pH của nước cola là của một phòng thí nghiệm ở Alabama [@reddy2016]. Các hằng số lấy từ bảng của Harvey [@harveyacpka2026].

| Thực phẩm | pH | Acid | Hằng số p$K_\mathrm{a}$ |
| --- | --- | --- | --- |
| giấm | 2,40 đến 3,40 | acetic acid | 4,757 |
| nước cốt chanh | 2,00 đến 2,60 | citric acid | 3,128; 4,761; 6,396 |
| nước bưởi chùm đóng hộp | 2,90 đến 3,25 | citric acid | |
| nước cam, California | 3,30 đến 4,19 | citric acid | |
| táo | 3,30 đến 4,00 | malic acid | 3,459; 5,097 |
| nho Concord | 2,80 đến 3,00 | tartaric acid | 3,036; 4,366 |
| rượu vang sherry | 3,37 | tartaric acid | |
| một loại nước cola | 2,37 | phosphoric acid | 2,148; 7,199; 12,35 |

Bảng này để suy nghĩ, không phải để làm đồ hộp hay đóng hũ. Muốn biết thực phẩm có giữ được an toàn trong hũ kín hay không thì cần một công thức đã được thử nghiệm.

1. *Ranh giới.* Ở pH nào thì hai dạng đầu tiên của một acid đổi chỗ cho nhau? Hãy viết con số này cho từng acid trong năm acid.
2. *Ba nhóm.* Hãy chia tám thực phẩm thành nhóm. Ở nhóm thứ nhất, phân tử còn nguyên thắng trong cả khoảng. Ở nhóm thứ hai, dạng có một điện tích thắng trong cả khoảng. Ở nhóm thứ ba, ranh giới nằm bên trong khoảng, và bạn không nói được.
3. *Có dạng thứ ba không?* Ở thực phẩm nào thì $\mathrm{HCit^{2-}}$ đến gần chiến thắng nhất? Hãy tính các tỉ phần ở đầu trên của khoảng.
4. *Tính.* Hãy tìm các tỉ phần trong nước cốt chanh ở pH 2,3, trong rượu sherry và trong nước cola.
5. *Một thứ giấm có bí mật.* Giấm ăn có khoảng 50 g acetic acid trong một lít, và khối lượng mol là 60,05 g/mol. Dòng của @sec:spc-line cho pH bao nhiêu, nếu trong đó không có gì khác? Danh sách lên đến 3,40. Hãy tính điện tích của acid ở pH này. Trong thứ giấm ấy còn phải có gì nữa?

:::

## So sánh {#sec:spc-shelf-compare}

**Ranh giới** là hằng số thứ nhất: 4,76; 3,13; 3,46; 3,04 và 2,15.

**Ba nhóm.** Trong @fig:spc-shelf bạn thấy cả ba nhóm trong một cái nhìn.

::: figure fig:spc-shelf {fig=a1-04-shelf-of-acids width=1}
Tám thực phẩm trên thang pH. Vạch dấu trên mỗi hàng là hằng số thứ nhất của acid ở hàng ấy. Thanh nào nằm bên trái vạch dấu của nó là một thực phẩm có phần lớn là phân tử còn nguyên. Số liệu: [@fda2007; @reddy2016].
:::

- Phân tử còn nguyên thắng trong giấm, trong nước cốt chanh và trong nho Concord. Với nho thì sát nút: ở pH 3,00 là 51 so với 47.
- Dạng có một điện tích thắng trong nước cam, trong rượu sherry và trong nước cola.
- Nước bưởi chùm và táo có ranh giới nằm bên trong khoảng. Ở đó không được dùng chữ "phần lớn".

Sau nước cốt chanh, nước cola là thứ chua nhất trong danh sách, vậy mà phần lớn phosphoric acid của nó đã cho đi một proton. Một thức uống chua đến đâu không cho bạn biết nó chứa dạng nào. Bạn cần cả pH *lẫn* hằng số.

**Một dạng thứ ba.** Nước cam ở pH 4,19 có 6 phần trăm acid còn nguyên, 74 phần trăm $\mathrm{H_2Cit^-}$, 20 phần trăm $\mathrm{HCit^{2-}}$ và gần như không có $\mathrm{Cit^{3-}}$. Trên pH 4,76 thì dạng thứ ba mới thắng.

**Các tỉ phần.** Nước cốt chanh ở pH 2,3 có 87 và 13 phần trăm, và một phần còn lại là 0,04. Rượu sherry có 30, 64 và 6 phần trăm. Nước cola có 37 và 63 phần trăm.

**Thứ giấm ấy.** Nồng độ là $50/60{,}05 = 0{,}83$ mol/L, và dòng ấy cho pH 2,42. Đây là đầu chua của danh sách. Ở pH 3,40, có 4,2 phần trăm acid đã phân li, nên nó mang $0{,}042 \times 0{,}83 = 0{,}035$ mol/L điện tích âm. $\ce{H3O+}$ chỉ cho 0,0004 mol/L điện tích dương. Vậy chừng 0,035 mol/L điện tích dương phải đến từ một ion khác. Cân bằng điện tích biết rằng ion ấy có ở đó, nhưng không biết tên nó. Tập F1 đã gặp cùng câu đố này với một quả chanh và tìm thấy potassium trong các bảng (F1, @sec:num-potassium). Hay là giấm ấy loãng hơn bạn nghĩ nhiều? Muốn có pH 3,40 mà không có ion nào khác, nó phải có ít hơn 0,01 mol/L, và không ai lại bán thứ đó với tên là giấm.

## Thay đổi một điều {#sec:spc-shelf-change}

Bây giờ hãy nghĩ đến năm acid này trong máu, ở pH 7,4. Ở đó, dạng nào của mỗi acid là phổ biến nhất? Với acid nào thì câu trả lời sát nút nhất, và dạng về nhì thua bao nhiêu? Để kiểm tra: bốn trong năm acid có từ 90 phần trăm trở lên ở dạng cuối cùng của chúng.
