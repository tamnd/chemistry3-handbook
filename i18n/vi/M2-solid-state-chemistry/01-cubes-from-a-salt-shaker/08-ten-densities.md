---
title: Mười khối lượng riêng và một chỗ lệch
source: content/M2-solid-state-chemistry/01-cubes-from-a-salt-shaker/08-ten-densities.md
source_hash: 172d7756
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có mười ô mạng từ một cơ sở dữ liệu, và mười khối lượng riêng đo được từ một cuốn sách tra cứu. Một bên đến từ tia X, bên kia đến từ cái cân. Hai bên có khớp nhau không? Chín trường hợp thì khớp. Một trường hợp thì không, và chẳng ai cài sẵn chỗ sai ấy cho bạn. Chúng tôi gặp nó khi lập bảng này.

::: lab lab:cub-ten-densities (Ô mạng nào không khớp?) {kind=data data=cells-of-m2}

**Người ta đã làm gì.** Mười tệp được lấy từ Crystallography Open Database, mỗi tệp có ô mạng và số đơn vị công thức. Các khối lượng riêng đo được thì nằm trong Handbook of Mineralogy, ở trang của khoáng vật có cùng công thức. Hai bên đến từ những mẫu khác nhau và những người khác nhau. Phần ghi chú của chương nêu nguồn của từng dòng.

**Các con số.** Ô mạng chỉ ghi một cạnh là khối lập phương.

| Chất rắn | Tệp | Ô mạng, pm | $Z_\mathrm{f}$ | $M$, g/mol | Đo được, g/cm³ |
| ------------ | ------------ | ------------ | ----- | ------- | ------------ |
| NaCl | 9003308 | 564,01 | 4 | 58,44 | 2,168 |
| TiO₂ | 9004141 | 459,3; 459,3; 295,9 | 2 | 79,87 | 4,23 |
| NaF | 9007457 | 463,40 | 4 | 41,99 | 2,79 |
| Cu₂O | 9007497 | 426,85 | 2 | 143,09 | 6,14 |
| AgCl | 9008597 | 547 | 4 | 143,32 | 5,556 |
| Ag | 9008459 | 408,62 | 4 | 107,87 | 10,5 |
| Au | 9008463 | 407,83 | 4 | 196,97 | 19,3 |
| FeS₂ | 5000115 | 541,79 | 4 | 119,97 | 5,018 |
| Fe₃O₄ | 9000926 | 839,58 | 8 | 231,53 | 5,175 |
| PbS | 9008694 | 593,62 | 4 | 239,26 | 7,58 |

Chất cuối cùng, lead sulfide (chì sunfua), là một khoáng vật mà không ai nên cầm chơi, vì chì độc, nhất là đối với trẻ em. Ở đây bạn chỉ làm việc với các con số của nó.

**Việc của bạn.**

1. **Dự báo.** Lệch nhau đến đâu thì bạn vẫn gọi là "khớp"? Trước khi tính, hãy viết ra một số phần trăm và lí do.
2. **Tính.** Dùng @eq:cub-density cho cả mười chất. Hai chất đầu thì bạn đã biết.
3. **So sánh.** Lấy từng khối lượng riêng tính được chia cho số đo được. Chất nào đứng tách ra?
4. **Kiểm tra phép đếm.** Một $Z_\mathrm{f}$ sai có giải thích được không? Khi ấy tỉ số sẽ là bao nhiêu?
5. **Đi ngược lại.** Hãy coi khối lượng riêng đo được của chất ấy là đúng. Khối lập phương phải có cạnh bao nhiêu?
6. **Phán xét.** Viết hai câu: điều bạn biết, và điều bạn sẽ tra tiếp.

:::

## So sánh

Hãy làm phần của mình trước. Đây là các con số của chúng tôi.

::: figure fig:cub-ten {fig=m2-01-density-of-ten-solids width=1}
Khối lượng riêng tính từ ô mạng chia cho số đo được, cho mười chất rắn của bài thực hành. Dải màu cho thấy một phần trăm về mỗi phía. Các ô mạng lấy từ các tệp, còn các số đo lấy từ những trang sách tra cứu ứng với bảng.
:::

- **Dự báo.** Một phần trăm là một ranh giới hợp lí. Cạnh sai không đến một phần nghìn, nên ô mạng cho khối lượng riêng đúng đến khoảng 0,3 phần trăm. Một khối lượng riêng trong sách tra cứu có thể lệch vài phần nghìn vì tạp chất, lỗ rỗng hoặc làm tròn.
- **Tính.** Theo thứ tự của bảng: 2,164; 4,249; 2,803; 6,110; 5,816; 10,50; 19,29; 5,010; 5,197 và 7,597 g/cm³.
- **So sánh.** Chín tỉ số nằm giữa 0,995 và 1,005. Silver chloride thì được 1,047.
- **Kiểm tra phép đếm.** Nếu có 3 hoặc 5 đơn vị công thức thay vì 4, tỉ số sẽ thay đổi một phần tư. Vậy phép đếm vô tội.
- **Đi ngược lại.** Từ 5,556 g/cm³ suy ra
$$ a = \left(\frac{4 \times \qty{143.32}{}}{\qty{6.022e23}{} \times \qty{5.556}{}}\right)^{1/3} \text{cm} = \qty{555.4}{pm}. $$
Trong tệp ghi 547 pm. Số ấy nhỏ hơn 1,5 phần trăm, và luỹ thừa bậc ba biến nó thành 4,7 phần trăm kia.
- **Phán xét.** Ta biết rằng tệp này và khối lượng riêng đo được này không thể cùng tả một thứ silver chloride. Chúng tôi đã tìm thêm. Trang sách tra cứu có ghi một ô mạng của riêng nó, với 5,554 Å, và đó đúng là cạnh mà khối lượng riêng đo được đòi hỏi [@handbookchlorargyrite]. Vậy cái cân và một phép đo tia X đứng về một phía, còn cái tệp thì đứng một mình ở phía kia. Tệp ấy lấy số từ một bộ sưu tập lớn năm 1963. Vì sao cạnh của nó ngắn hơn thì chúng tôi không biết, và trong tệp cũng không nói.

**Dữ liệu loại trừ được điều gì.** Rằng mọi con số trong một cơ sở dữ liệu đều đúng vì nó nằm trong cơ sở dữ liệu.

**Chúng không nói được điều gì.** Vì sao tệp ấy lệch: do viết nhầm, do đo một mẫu khác hay do đo ở một nhiệt độ khác. Muốn biết, bạn phải mở nguồn đứng sau nó.

Từ nay bạn có một thói quen chỉ tốn một phút: trước khi dùng một ô mạng, hãy tính khối lượng riêng của nó.

Chưa có người nào cầm chương này trên tay mà làm bài thực hành ấy. Chúng tôi đã tính lại các con số bằng một chương trình.
