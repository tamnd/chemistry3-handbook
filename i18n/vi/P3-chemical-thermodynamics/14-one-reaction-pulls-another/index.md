---
title: Phản ứng này kéo phản ứng kia
source: content/P3-chemical-thermodynamics/14-one-reaction-pulls-another/index.md
source_hash: 01191a48
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:cou-opening {fig=p3-14-opening-three-metals width=1}
Ba kim loại, cùng những niên đại xưa nhất mà chúng tôi tìm được cho việc làm ra mỗi kim loại từ quặng của nó. Đây là hình vẽ, và các đồ vật là ví dụ.
:::

<!-- chb:allow W006 a key for a door -->
Một cái nồi đồng, một chiếc chìa khoá sắt và một tờ lá nhôm nằm trên bàn (@fig:cou-opening). Cả ba kim loại từng là đá, và trong mỗi hòn đá, kim loại liên kết với oxygen, hoặc có thể được đưa về dạng ấy. Muốn lấy được kim loại, phải có người lấy oxygen đi.

Với đồng, người ta đã làm việc này từ khoảng 7000 năm trước, ở Belovode thuộc Serbia [@radivojevic2021]. Sắt đến sau đó vài nghìn năm. Sắt luyện đầu tiên ở Anatolia muộn hơn năm 2000 trước Công nguyên một chút, và mãi đến khoảng năm 600 trước Công nguyên thì sắt mới phổ biến ở vùng Cận Đông [@erbsatullo2019]. Nhôm phải đợi đến thế kỉ 19, và chỉ sau năm 1886 nó mới rẻ [@kvande2014]. Thế mà trong đất đá dưới chân bạn, nhôm nhiều hơn sắt, và nhiều hơn đồng rất xa.

Vậy thứ tự này không phải là thứ tự của cái gì có nhiều. Phải chăng người thời đồ đồng kém khôn hơn những người đến sau? Họ có lửa, có than củi và có lòng kiên nhẫn, và với ba thứ ấy họ làm ra đồng và thiếc. Cũng với ba thứ ấy, chúng tôi không biết ai đã làm được nhôm. Có điều gì đó trong chính hòn quặng nói không.

Không oxide nào trong số này tự nó rời ra, kể cả oxide đỏ của đồng. Nếu bạn hỏi các bảng của Chương 3 xem ở 1000 K quặng thiếc có tách thành thiếc và oxygen không, câu trả lời là một số dương lớn. Vậy mà một đống lửa than củi đã biến thứ quặng ấy thành kim loại. Than củi có một phản ứng của riêng nó, chạy xuống dốc, và bằng cách nào đó phản ứng này kéo phản ứng kia đi theo.

Một phản ứng kéo một phản ứng khác như thế nào? Đó là câu hỏi cuối cùng của tập này. Câu trả lời cần một dòng đại số và một điều kiện, và điều kiện là thứ người ta hay quên. Có nó, bạn vẽ được một tấm bản đồ để đọc ra thứ tự của các kim loại. Cũng phần đại số ấy cho bạn biết một tế bào trong cơ thể bạn lấy gì để trả cho đường ăn của nó. Và cuối cùng, bạn sẽ đặt bốn định luật của cả tập lên một trang giấy.

## Mục tiêu

Sau chương này, bạn có thể:

- cộng hai phản ứng cùng với $\Delta G^\circ$ của chúng và nhân các hằng số của chúng, và nói hai phản ứng phải có chung cái gì thì phản ứng này mới kéo được phản ứng kia;
- vẽ đường của một oxide trên tấm bản đồ $\Delta G^\circ$ theo nhiệt độ, và dựa vào entropy mà nói vì sao nó đi lên và nó gãy ở đâu;
- đọc từ bản đồ xem kim loại nào lấy oxygen của kim loại nào, và từ nhiệt độ nào thì carbon làm được việc ấy;
- tính năng lượng mà một tế bào nhận từ ATP ở các nồng độ của chính nó, và nói vì sao đó không phải là năng lượng của một liên kết bị phá;
- nói bằng mỗi định luật một câu xem bốn định luật của nhiệt động lực học cho phép gì và cấm gì.

## Bạn đã sẵn sàng chưa?

1. Một phản ứng có $\Delta G^\circ = \qty{-11.4}{kJ/mol}$ ở 298 K. $K$ lớn bao nhiêu?
2. Ở áp suất không đổi, $G$ của một chất thay đổi bao nhiêu khi nhiệt độ tăng 1 K?
3. Một phản ứng tạo ra một mol khí từ các chất rắn. Khi nóng lên, $\Delta G^\circ$ của nó tăng hay giảm?
4. Các hoạt độ ở hai vế của một phản ứng cho thương số $Q_\mathrm{r}$ nhỏ hơn $K$. Phản ứng đi theo chiều nào?

Các câu trả lời là: 100; thay đổi $-S$, với $S$ là entropy của chất ấy; giảm; chiều thuận.

Nếu có câu nào khó, đây là những điều bạn cần.

- $\Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}$ (@eq:far-gibbs-quotient). Khi cân bằng, $\Delta G = 0$ và $Q_\mathrm{r} = K$, nên $\Delta G^\circ = -RT\ln K$ (@eq:far-gibbs-constant). Chương 12 có lí do của cả hai.
- Độ dốc của $G$ theo $T$ ở áp suất không đổi là $-S$ (Chương 6). Một hiệu của $G$ thì có hiệu của $S$ trong độ dốc của nó. Vậy $\Delta G^\circ$ giảm theo nhiệt độ khi phản ứng tạo ra khí, vì chất khí có nhiều entropy.
- Hoạt độ của một chất rắn tinh khiết là 1, và hoạt độ của một khí lí tưởng là áp suất của nó chia cho \const{p_std} (Chương 10).

## Dự đoán

Hãy hình dung một phòng thí nghiệm nung bốn thứ bột trong bốn cái ống kín, bên trong không có gì khác: oxide đỏ của đồng, oxide thiếc, oxide kẽm và oxide nhôm. Các ống cứ nóng dần lên. Oxide nào nhả bớt oxygen của nó trước tiên?

Chỉ làm việc này trên giấy. Hãy viết ra thứ tự mà bạn chờ đợi, cùng một lí do. @sec:cou-oxygen-scale có các con số.
