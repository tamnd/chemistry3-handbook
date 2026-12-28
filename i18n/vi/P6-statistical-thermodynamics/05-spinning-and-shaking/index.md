---
title: Quay và dao động
source: content/P6-statistical-thermodynamics/05-spinning-and-shaking/index.md
source_hash: 8d5c3737
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nghĩ đến một mol chất khí trong bình kín, ấm lên một độ. Argon đòi 12,5 jun. Nitơ đòi 20,8, còn hơi iodine (iot) đòi 28,6. Vào một ngày ấm, hydrogen (hiđro) đòi 20,5. Nhưng ở −220 °C, cũng hydrogen ấy chỉ đòi 12,5, đúng như argon. Vì sao lại có những bậc như thế, và vì sao hydrogen bước xuống một bậc khi bị làm lạnh?

::: figure fig:stp-opening {fig=p6-05-opening-staircase width=1}
Nhiệt dung đẳng tích của sáu mẫu, vẽ thành cầu thang. Mỗi bậc cao hơn bậc trước một $R$. Bên cạnh mỗi bậc là chuyển động góp vào ở đó. Chlorine (clo) ngồi giữa hai bậc.
:::

@fig:stp-opening vẽ cái cầu thang ấy. Tên trên các bậc là tên của ba chuyển động. Phân tử bay được, quay được, và các liên kết của phân tử dao động được. Ở Chương 4, phân tử chỉ biết bay, và với argon thế là đủ. Với nitơ, đếm chuyển động bay cho 150,4 J/(K mol) entropy, mà bảng số ghi 191,6. Bây giờ ta đi tìm phần còn lại.

::: figure fig:stp-three-views {fig=p6-05-three-views-warm-gas width=1}
Ba cách nhìn một chất khí ấm. Trái: một bình kín có dây đốt, và hai con số bạn đo được. Giữa: các phân tử bay, quay và dao động. Phải: ba cái tổng, mỗi chuyển động một cái, và tích của chúng.
:::

Đường đi là đường của @fig:stp-three-views. Bạn lấy các mức của một chuyển động từ Q1, cộng các thừa số Boltzmann của chúng, rồi đọc năng lượng và entropy từ cái tổng. Mỗi chuyển động trong ba chuyển động ấy cần một trang giấy. Cuối cùng, bạn tính nhiệt dung của carbon dioxide (cacbon đioxit) bằng bút chì. Rồi bạn đem so với một phép đo năm 1952, và hai con số khớp nhau đến một phần nghìn.

## Mục tiêu

Sau chương này, bạn có thể:

- nhìn hai nhiệt độ mà nói chuyển động nào của phân tử đang thức;
- cộng chuyển động quay của phân tử từng số hạng một, và nói công thức ngắn tốt đến đâu;
- nói vì sao phân tử có hai đầu giống nhau thì có số 2, và đếm con số này cho các phân tử khác;
- tìm nhiệt dung của một liên kết dao động ở bất kì nhiệt độ nào;
- nói khi nào mỗi bình phương trong năng lượng có $\tfrac12kT$, và khi nào thì không;
- tính nhiệt dung của oxygen và của carbon dioxide, rồi so với các phép đo;
- dựng entropy của nitơ, của oxygen và của hơi nước từ các phần của chúng.

## Bạn đã sẵn sàng chưa?

1. Phân tử quay có những mức nào, và mức $J$ có bao nhiêu trạng thái?
2. Liên kết dao động có những mức nào?
3. Một cái thang có các bậc đều $\varepsilon$ và không có điểm cuối. Tổng $q$ của nó là gì?
4. Từ $q$, bạn lấy năng lượng ra thế nào, và lấy entropy ra thế nào?
5. Chuyển động bay của một mol góp bao nhiêu vào $C_V$?

Các câu trả lời là: năng lượng bằng $J(J+1)$ nhân với một hằng số, và mức ấy có $2J+1$ trạng thái (@law:vib-rotor). Đó là các nấc của một cái thang có bậc đều (@law:vib-ladder). Tổng là $1/(1-\mathrm{e}^{-\varepsilon/(kT)})$ (@eq:prt-ladder). Năng lượng là $kT^2$ nhân với độ dốc của $\ln q$ (@eq:prt-energy-one), còn entropy là @eq:prt-entropy. Chuyển động bay góp $\tfrac32R$ (@eq:mon-energy).

## Dự đoán

Carbon monoxide (cacbon monoxit) và nitơ gần như là một cặp sinh đôi. Cả hai đều có hai nguyên tử, 14 electron và 28 u. Liên kết của chúng dài gần bằng nhau và cứng gần bằng nhau. Một trong hai khí có entropy lớn hơn khí kia 6 J/(K mol). Đó là khí nào, và vì sao? Hãy viết ra điều bạn đoán, kèm một lí do. Mục thứ ba có câu trả lời.
