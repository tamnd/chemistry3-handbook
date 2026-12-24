---
title: Một tinh thể từ nơi xa
source: content/F5-programming-and-data-for-chemists/12-databases/04-one-crystal-from-far-away.md
source_hash: 256c58d0
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ chương trình ra phố, để hỏi một câu. Chúng ta có thể hỏi bất cứ thứ gì. Chúng ta hỏi về nước đá, vì khi ấy có thể kiểm tra câu trả lời bằng một điều bạn biết từ trong bếp: nước đá nổi.

## Câu hỏi thật đầu tiên {#sec:dbs-cod}

Crystallography Open Database sưu tập các tinh thể: ô mạng lớn bao nhiêu, và các nguyên tử nằm ở đâu. Nó bắt đầu từ năm 2003, do những người nghiên cứu tinh thể làm ra, cho tất cả mọi người [@grazulis2012]. Khi chúng tôi xem vào tháng 12 năm 2026, nó có 535 110 mục [@cod2026]. Phần lớn lấy từ những bài báo trong đó có người báo cáo một phép đo.

Trước khi cho chương trình đi, chúng ta tự tay làm những gì @alg:dbs-ask nói. Nơi này không có trang quy định: địa chỉ `/robots.txt` cho 404. Trang đầu nói rằng dữ liệu được dùng tự do vào mọi việc. Vậy một câu hỏi thong thả là chuyện được hoan nghênh. Vào ngày bạn thử, hãy tự mình xem lại, vì tất cả những điều này có thể thay đổi.

Có một thứ chúng tôi không đọc được. Cũng những người ấy có một trang wiki với nhiều lời khuyên hơn, và máy tính của chúng tôi không tin chứng chỉ của nó. Chứng chỉ là giấy tờ tuỳ thân của một nơi trên mạng, và ở đây giấy tờ ấy có gì đó không ổn. Chương trình nào thuộc loại này cũng có một cái công tắc nói "cứ đi tiếp, tôi không quan tâm". Chúng tôi không dùng nó, và chúng tôi không đọc trang wiki ấy. Cửa đóng là cửa đóng, ngay cả khi có lẽ chỉ vì ổ khoá bị gỉ.

```go file=examples/F5/cmd/12-ice/main.go region=ice
file, err := a.Get("https://www.crystallography.net/cod/1538173.cif")
if err != nil {
    fmt.Println(err)
    return
}
volume, err1 := ask.Field(string(file), "_cell_volume")
units, err2 := ask.Field(string(file), "_cell_formula_units_Z")
if err1 != nil || err2 != nil {
    fmt.Println(err1, err2)
    return
}
fmt.Println("volume", volume, "Å³, units", units)
fmt.Printf("density %.3f g/cm³\n", ask.Density(units, 18.015, volume))
```

Chương trình hỏi lấy tệp, rút từ đó ra hai con số, và in khối lượng riêng. Chúng tôi chạy nó vào ngày 24 tháng 12 năm 2026.

```text
volume 129.171 Å³, units 4
density 0.926 g/cm³
2 questions went out
```

Có hai câu hỏi đi ra: một câu cho trang quy định, và một câu cho bản ghi. Chúng tôi khởi động nó lần thứ hai. Bây giờ câu trả lời đến từ kho, và dòng cuối là `0 questions went out`.

Tệp ấy là một văn bản thường có 83 dòng. @fig:dbs-cif cho thấy vài dòng.

::: figure fig:dbs-cif {fig=f5-12-lines-of-a-crystal-file width=1}
Sáu dòng trong tệp của mục 1538173. Mỗi dòng có một cái tên và một giá trị, không có đơn vị. Đơn vị nằm trong quy tắc của dạng tệp này: ångström, độ, ångström khối. Dữ liệu: Goto, Hondoh và Mae [@goto1990].
:::

Dòng kết thúc bằng `_Z` nói trong một ô mạng có bao nhiêu đơn vị công thức. Với nước đá, đó là 4 phân tử. Hàm `Field` đi qua các dòng và lấy dòng có đúng cái tên.

```go file=examples/F5/ask/record.go region=cell
// Field gives the number that stands behind a name in a crystal file.
func Field(file, name string) (float64, error) {
    for _, line := range strings.Split(file, "\n") {
        words := strings.Fields(line)
        if len(words) == 2 && words[0] == name {
            value, _, _ := strings.Cut(words[1], "(") // 4.506(2) becomes 4.506
            return strconv.ParseFloat(value, 64)
        }
    }
    return 0, fmt.Errorf("found no line %s with one value", name)
}

// Density gives g/cm³ from the units in the cell, their molar mass in g/mol,
// and the volume in Å³.
func Density(units, mass, volume float64) float64 {
    return units * mass / (0.602214076 * volume)
}
```

Có một chi tiết nấp trong hàm thứ nhất. Các tệp tinh thể thường viết `4.506(2)`, nghĩa là chữ số cuối không chắc chắn, có thể lệch 2. Dòng có `Cut` chỉ lấy phần đứng trước dấu ngoặc. Chương trình nào không biết thói quen này thì dừng lại ở đây, và như thế vẫn hơn một chương trình đọc thành 45062.

## Cho nước đá nổi {#sec:dbs-density}

Làm sao thử một bản ghi từ nơi xa, khi ta không có bản ghi nào khác? Ta cần một định luật buộc các con số của nó lại với nhau, và một điều mà ta đã biết. Với tinh thể thì có một định luật tốt. Ô mạng là một cái hộp nhỏ. Ta biết trong đó có gì, và biết nó lớn bao nhiêu. Vậy ta biết khối lượng riêng.

::: law law:dbs-density (Khối lượng riêng của tinh thể, tính từ ô mạng) {lean="none: đó là một khối lượng chia cho một thể tích, với một ô mạng lặp lại"}
Một tinh thể có $Z$ đơn vị công thức trong một ô mạng thể tích $V$ thì có khối lượng riêng

$$\rho = \frac{Z M}{N_\mathrm{A} V}.$$ {#eq:dbs-density}

Ở đây $M$ là khối lượng mol và $N_\mathrm{A} = \qty{6.02214076e23}{1/mol}$. Nó đúng cho một tinh thể không có chỗ trống, trong đó mọi ô mạng đều chứa những thứ như nhau.
:::

Trong định luật này không có gì sâu xa. $Z M / N_\mathrm{A}$ là khối lượng của những gì nằm trong một cái hộp, và tinh thể chỉ gồm toàn những hộp như thế. Tính bằng xentimét khối thì thể tích của ô mạng là một số bé tí, nên ta dùng một mẹo với các đơn vị: $\qty{1}{Å^3} = 10^{-24}\,\mathrm{cm^3}$, và $6{,}02214 \times 10^{23} \times 10^{-24} = 0{,}602214$. Đó là con số lạ trong hàm `Density`.

::: example ex:dbs-ice (Bản ghi có nổi không?)
Ô mạng của nước đá có thể tích 129,171 Å³ và chứa bốn phân tử nước. Khối lượng riêng là bao nhiêu?

*Khối lượng trong ô mạng.* $4 \times 18{,}015 = 72{,}06$ g cho một mol ô mạng.

*Thể tích.* $0{,}602214 \times 129{,}171 = 77{,}789$ cm³ cho một mol ô mạng.

*Chia.* $72{,}06 / 77{,}789 = \qty{0.926}{g/cm^3}$.

*So sánh.* Nước đá ở 0 °C có 0,917 g/cm³ [@iapws2009]. Tinh thể này được đo ở −30 °C, và nước đá càng lạnh thì khối lượng riêng càng lớn thêm một chút. Hai con số khớp nhau, sai khác khoảng 1 phần trăm. Và 0,926 nhỏ hơn 1, vậy tinh thể sẽ nổi.

*Một chỗ sai thì trông ra sao?* Nếu có người gõ $Z$ = 2, ta sẽ được 0,463, chỉ bằng nửa nước đá mà bạn biết. Với $Z$ = 8 thì được 1,853, và thứ nước đá ấy sẽ chìm như một hòn đá. Chẳng ai cần tra bảng để thấy điều đó.
:::

::: figure fig:dbs-density-test {fig=f5-12-density-as-a-test width=1}
Khối lượng riêng tính ra khi trong ô mạng có hai, bốn và tám phân tử. Dải màu là khối lượng riêng của nước đá theo một công thức độc lập. Chỉ một điểm nằm trong dải.
:::

::: figure fig:dbs-cell {fig=f5-12-cell-of-ice width=0.8 interactive=cell-of-ice}
Ô mạng của nước đá với bốn nguyên tử oxygen. Cả bốn đều nằm bên trong hộp, hai nguyên tử gần đáy hoặc gần nắp và hai nguyên tử gần giữa. Hãy xoay hộp và đếm. Hình chỉ vẽ oxygen. Dữ liệu: Goto, Hondoh và Mae [@goto1990].
:::

Phép thử này rất nhạy với một số lỗi và mù với những lỗi khác. Nó thấy một số $Z$ sai, một cạnh sai, hai chữ số đổi chỗ trong thể tích. Nó không thấy nhiệt độ. Và nó không thấy các nguyên tử nằm ở đâu. Cũng trong tệp này, có một oxygen và một hydrogen cách nhau 1,001 Å, còn phần tóm tắt của bài báo thì nói 0,82 Å cho cùng liên kết ấy. Chúng tôi nhận ra điều này khi làm việc với cùng tinh thể ấy ở Tập F1. Chúng tôi không biết con số nào là một lần trượt tay, hay có một lí do chính đáng nào đó. Trong cả hai trường hợp, khối lượng riêng vẫn như nhau, vì một nguyên tử xê dịch bên trong hộp không làm thay đổi khối lượng của hộp.

Vậy một bản ghi qua được một phép thử thì đáng tin hơn, nhưng chưa phải là hoàn hảo. Hãy nói bạn đã thử gì. "Khối lượng riêng của ô mạng khớp, sai khác khoảng 1 phần trăm" là một câu tốt. "Bản ghi này đúng" thì không.

::: figure fig:dbs-check-cell {fig=f5-12-check-cell width=1}
Dùng cho câu 2 của phần tự kiểm tra bên dưới. Ba ô mạng, kèm khối lượng riêng mà người ta đo bằng cân. Có một ô không khớp.
:::

::: check chk:one-crystal-from-far-away
1. Chúng tôi đã tự tay làm gì trước khi chương trình đặt câu hỏi thật đầu tiên?
2. Hãy tính khối lượng riêng cho từng ô trong ba ô mạng ở @fig:dbs-check-cell. Bản ghi nào có lỗi, và đó có thể là lỗi gì?
3. Chương trình chạy vào hai ngày. Vì sao lượt chạy thứ hai không gửi câu hỏi nào, kể cả cho trang quy định?
4. Một bản ghi của nước đá cho khối lượng riêng đúng. Hãy nêu hai điều trong đó vẫn có thể sai.
:::
