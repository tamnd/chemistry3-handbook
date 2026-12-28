---
title: Tóm tắt
source: content/M1-polymer-chemistry/06-networks-and-gels/summary.md
source_hash: 1cf6c518
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở mỗi đơn vị chỉ một câu hỏi, *có bao nhiêu lối dẫn đi tiếp*, và bạn biết có tấm lưới hay không. @fig:gel-summary-tree gói cả chương trong một bức hình.

::: figure fig:gel-summary-tree {fig=m1-06-summary-tree width=1}
Từ các cánh tay đến tấm lưới: cuộc đi dạo với $f - 1$ lối của nó, hai trung bình, và phần của tấm lưới. Với những đơn vị có ba cánh tay như nhau. Kết quả tính.
:::

1. Những đơn vị có hai cánh tay làm ra mạch thẳng. Có cánh tay thứ ba thì phân tử càng lớn càng có nhiều cánh tay tự do, @eq:gel-free-arms.
2. Số cánh tay thuộc về một phân tử *trong một phản ứng cho trước* (@def:gel-functionality).
3. Một tấm lưới là một phân tử đi từ thành này sang thành kia (@def:gel-network).
4. Tấm lưới đến khi trung bình mỗi liên kết nối dẫn đến nhiều hơn một liên kết nối mới (@der:gel-tree).
5. Với ba cánh tay như nhau, đó là ở một nửa, và nhiều cánh tay hơn thì sớm hơn.
6. Khi có một bạn hai cánh tay, cuộc đi dạo cần hai liên kết nối từ nút này sang nút kia. Điểm gel là một căn bậc hai, @eq:gel-critical-partner.
7. Ở điểm gel, trung bình khối không còn giới hạn, còn trung bình số vẫn nhỏ (@der:gel-mass-average).
8. Sau điểm gel có một phân tử khổng lồ. Phần rời giảm nhanh (@der:gel-loose-share).
9. Một phép ước lượng từ trung bình số thì đến quá muộn (@law:gel-carothers-too-late).
10. Một gel thật đến muộn hơn một chút so với cái cây, vì các vòng làm phí liên kết nối (@sec:gel-ring-wastes).
11. Một bạn cứng gần như không tạo vòng, và với nó gel đến đúng chỗ của phép đếm (@sec:gel-test).
12. Tấm lưới có liên kết hoá học không nóng chảy. Tấm lưới có liên kết nối yếu có thể mở ra rồi hình thành lại (@sec:gel-melt-or-not).

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $p_\mathrm{c} = 1/(f-1)$ | @eq:gel-critical | các cánh tay như nhau, một khả năng cho tất cả, không có vòng |
| $p_\mathrm{c} = 1/\sqrt{s\,(f-1)}$ | @eq:gel-critical-partner | nút có $f$ cánh tay, một bạn có hai, không có vòng |
| $X_\mathrm{w} = (1+p)/(1-2p)$ | @eq:gel-mass-average | ba cánh tay như nhau, trước điểm gel |
| $X_\mathrm{n} = 1/(1-\tfrac32p)$ | @eq:gel-number-average | ba cánh tay như nhau, trước điểm gel |
| $w_\mathrm{sol} = [(1-p)/p]^3$ | @eq:gel-loose | ba cánh tay như nhau, sau điểm gel |
| $p = 2/f_\mathrm{av}$ | @eq:gel-older | phép ước lượng cũ; nó quá cao |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị đo | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $f$ | số cánh tay của một đơn vị trong một phản ứng cho trước | @def:gel-functionality |
| $f_\mathrm{av}$ | số cánh tay trung bình của một hỗn hợp | @sec:gel-mean-arms |
| $p$ | phần các cánh tay đã phản ứng; khi có bạn thì là của loại thiếu | @sec:gel-one-in-two-out |
| $p_\mathrm{c}$ | độ chuyển hoá ở điểm gel | @def:gel-gel-point |
| $s$ | độ cân đối: số cánh tay của loại thiếu chia cho số cánh tay kia, bằng 1 hoặc nhỏ hơn | @der:gel-with-a-partner |
| $b$ | số đơn vị trung bình trong nhánh nằm sau một liên kết nối | @sec:gel-stand-on-a-unit |
| $u$ | khả năng để con đường đi qua một cánh tay dừng lại | @der:gel-loose-share |
| $w_\mathrm{sol}$ | phần khối lượng còn rời | @der:gel-loose-share |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| điểm gel với ba, bốn và sáu cánh tay như nhau | 0,50; 0,33; 0,20 |
| cũng thế với một bạn hai cánh tay khi cân đối | 0,71; 0,58; 0,45 |
| trung bình số ở điểm gel, ba cánh tay | 4 đơn vị |
| trong tấm lưới ở $p = 0{,}6$, ba cánh tay | 70 phần trăm khối lượng |
| một gel đã đo: phép đếm, thí nghiệm, phép ước lượng cũ | 0,59; 0,66; 0,75 |

## Gấp sách lại

1. Hãy vẽ một cuộc đi dạo trên một cái cây có bốn cánh tay ở mỗi đơn vị. Khi nào nó không bao giờ dừng?
2. Hãy giải thích cho một người bạn vì sao một hỗn hợp ngừng chảy từ rất lâu trước khi phản ứng xong.
3. Vì sao ở điểm gel một trung bình không còn giới hạn, còn trung bình kia có giá trị nhỏ?
4. Một vòng làm gì với điểm gel, và bạn có thể kiểm tra điều đó bằng thí nghiệm nào?
5. Khi nóng, điều gì xảy ra với một tấm lưới có liên kết hoá học, với một tấm lưới gelatin, và với một đám đông các mạch không có nút?
