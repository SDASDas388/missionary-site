"""C++ 知识：数组、指针与字符串"""

import streamlit as st

_SCORES = (10, 20, 30, 40)


def _part(title: str, body: str) -> None:
    with st.container(border=True, height="stretch"):
        st.markdown(f"**{title}**")
        st.markdown(body)


def _show_array_slot() -> None:
    index = st.slider("看 scores 的哪一格", 0, 3, 1, key="cpp_array_index")
    value_card, place_card = st.columns(2)
    with value_card:
        st.metric(f"scores[{index}]", _SCORES[index])
    with place_card:
        st.metric("距离首元素的字节", index * 4)
    st.markdown(
        f"`scores[{index}]` 里的数是 **{_SCORES[index]}**。"
        f"四个 `int` 紧挨着放，每个 4 字节，所以这一格在首元素之后 **{index * 4}** 字节。"
        "下标从 0 开始，最后一格是 `scores[3]`。"
    )


def _show_dereference() -> None:
    step = st.segmented_control(
        "程序执行到哪一次赋值",
        ["i = 10", "i = 12"],
        default="i = 10",
        required=True,
        key="cpp_ptr_step",
    )
    value = 10 if step == "i = 10" else 12
    left, right, address = st.columns(3)
    with left:
        st.metric("i", value)
    with right:
        st.metric("*ptr", value)
    with address:
        st.metric("&i 和 ptr 里保存的地址", "同一处")
    st.markdown(
        f"`ptr` 保存的是 `i` 的地址。`i` 改成 **{value}** 之后，`*ptr` 读到的也是 **{value}**。"
        "地址没有换，换的是这块内存里的数。这就是 `dereference.cpp` 里两次打印看到的关系。"
    )


def _show_pointer_walk() -> None:
    index = st.slider("从首元素往前走几格", 0, 3, 2, key="cpp_ptr_walk")
    st.metric(f"*(scores + {index})", _SCORES[index])
    st.markdown(
        f"`scores + {index}` 不是地址数字加 {index}，而是往后跳 {index} 个 `int`。"
        f"`*(scores + {index})` 和 `scores[{index}]` 是同一个数 **{_SCORES[index]}**。"
    )


def _show_vector() -> None:
    count = st.slider("vector 里有几个分数", 0, 4, 3, key="cpp_vector_count")
    shown = _SCORES[:count]
    text = "、".join(str(item) for item in shown) if shown else "（空）"
    size_card, front_card = st.columns(2)
    with size_card:
        st.metric("scores.size()", count)
    with front_card:
        st.metric("当前元素", text)
    st.markdown(
        f"`vector<int>` 自己记住长度 **{count}**。继续 `push_back` 时，它会在需要的时候申请更大的一块内存，并把已有元素搬过去。"
        "元素离开 `vector` 的生命期时，由 `vector` 析构它们。"
    )


def _show_copy() -> None:
    kind = st.segmented_control(
        "backup 怎样得到 pool 的数据",
        ["浅层复制", "深层复制"],
        default="浅层复制",
        required=True,
        key="cpp_copy_kind",
    )
    pool_card, backup_card = st.columns(2)
    if kind == "浅层复制":
        with pool_card:
            _part("pool", "指针指向一块内容为 `pool` 的内存。")
        with backup_card:
            _part("backup", "只抄到了同一个指针。两个对象看的是同一块内存。")
        st.error(
            "后面如果把这块内存改成 `rim`，`pool` 和 `backup` 都会读到 `rim`。"
            "两个析构函数再对同一地址 `delete`，内存会被释放两次。",
            title="浅层复制",
        )
    else:
        with pool_card:
            _part("pool", "自己的内存里是 `pool`。")
        with backup_card:
            _part("backup", "另外申请一块内存，把字符抄进去。随后各自修改、各自 `delete`。")
        st.success(
            "复制之后两块内存各有一份 `pool`。改其中一块，另一块保持原样。",
            title="深层复制",
        )


def _show_pointer_reference() -> None:
    notes = {
        "先不绑定任何对象": (
            "指针",
            "`int* ptr = nullptr;` 可以先表示“现在不指向对象”。引用在声明时必须绑到一个已有对象上，例如 `int& ref = i;`。",
        ),
        "中途改绑到别的对象": (
            "指针",
            "`ptr = &other;` 让指针改去保存另一个地址。引用一旦绑上 `i`，这个名字在它的生命期里就一直是 `i`。",
        ),
        "函数里修改调用者的变量": (
            "两种都可以",
            "指针参数写成 `void add(int* value)`，调用时写 `add(&n)`，函数里用 `*value` 修改 `n`。"
            "引用参数写成 `void add(int& value)`，调用时写 `add(n)`，函数里直接写 `value`。",
        ),
        "访问时要不要写 *": (
            "引用不用写",
            "引用就是对象的另一个名字，`ref = 12` 改的是 `i`。指针里存的是地址，要先写 `*ptr` 才碰到那块内存。",
        ),
    }
    question = st.segmented_control(
        "想做的事",
        list(notes),
        default="先不绑定任何对象",
        required=True,
        wrap=True,
        key="cpp_ptr_ref",
    )
    who, text = notes[question]
    st.info(text, title=who)


def render() -> None:
    st.markdown(
        """
        数组把同一类型的一组对象排在连续内存里。指针保存某一个对象的地址，用来访问那块内存。
        字符串是字符的序列。这一章从数组的声明和存储开始，再看指针怎样指向对象、怎样在数组上移动、怎样把地址传进函数，
        然后是 `new` / `delete`、`vector`、深层复制和浅层复制，最后把指针和上一章学过的引用放在一起比较。
        """
    )

    st.markdown("## 1. 数组")
    st.markdown("### 数组的声明与使用")
    st.markdown(
        """
        声明数组时写出元素类型、名字和元素个数。个数必须在编译时确定。使用时用下标取出其中一格，下标从 0 数起。
        """
    )
    st.code(
        """
        int scores[4];
        scores[0] = 10;
        scores[1] = 20;
        scores[2] = 30;
        scores[3] = 40;

        int total = scores[0] + scores[3]; // 50
        """,
        language="c++",
    )
    _show_array_slot()

    st.markdown("### 数组的存储与初始化")
    st.markdown(
        """
        数组的元素在内存里按声明的顺序紧挨着存放。初始化可以在声明时给出花括号列表。列表比长度短时，剩下的元素用 0 初始化。方括号里不写长度时，长度等于列表里的个数。
        """
    )
    listed, partial, deduced = st.columns(3)
    with listed:
        _part("`int a[4] = {10, 20, 30, 40};`", "四格分别是 10、20、30、40。")
    with partial:
        _part("`int b[4] = {10, 20};`", "前两格是 10 和 20，后两格是 0。")
    with deduced:
        _part("`int c[] = {10, 20, 30};`", "编译器数出长度是 3。")
    st.markdown(
        "二维数组是数组的数组，例如 `int grid[2][3]`。它在内存里仍然是连续的一串，先放完第一行的 3 个，再放第二行的 3 个。"
    )

    st.markdown("### 数组作为函数参数")
    st.markdown(
        """
        数组名作为实参时，传进去的是首元素的地址。形参写成 `int data[]` 或 `int* data`，在这种参数位置上是同一件事。
        函数里的 `sizeof(data)` 得到的是指针的大小，不是整个数组的字节数，所以元素个数要另用一个参数带进去。
        """
    )
    st.code(
        """
        int sum(const int* data, int n) {
            int total = 0;
            for (int i = 0; i < n; ++i) {
                total += data[i];
            }
            return total;
        }

        int scores[4] = {10, 20, 30, 40};
        int total = sum(scores, 4); // 100
        """,
        language="c++",
    )
    st.markdown("`const int*` 表示函数通过这个地址读取元素，不改数组里的数。")

    st.markdown("### 对象数组")
    st.markdown(
        """
        数组的元素可以是类的对象。每一格都会调用构造函数。没有默认构造函数的类，必须在初始化列表里为每个元素提供构造参数。
        数组离开作用域时，元素按构造的相反顺序析构。
        """
    )
    st.code(
        """
        Circle pools[2] = {Circle(10), Circle(13)};
        float rim = pools[1].area();
        // 先析构 pools[1]，再析构 pools[0]
        """,
        language="c++",
    )

    st.markdown("## 2. 指针")
    st.markdown("### 指针的内存空间的访问方式")
    st.markdown(
        """
        每个对象在运行时占用一块内存，这块内存有地址。指针变量里保存的就是这样一个地址。
        通过指针访问对象，是先拿到地址，再按指针的类型去读、写那一块。
        """
    )

    st.markdown("### 指针变量的声明")
    st.code(
        """
        int i = 10;
        int* ptr = &i;   // ptr 的类型是“指向 int 的指针”
        int* empty = nullptr; // 明确表示当前不指向对象
        """,
        language="c++",
    )
    st.markdown("`int*` 是类型，`ptr` 是变量名。一条声明里有多个名字时，星号要各自写上：`int *first, *second;`。")

    st.markdown("### 与地址相关的运算：`*` 和 `&`")
    star, amp = st.columns(2)
    with star:
        _part("`*ptr`", "取指针所指向的对象。`ptr` 指向 `i` 时，`*ptr` 就是 `i`。给 `*ptr` 赋值，就是给 `i` 赋值。")
    with amp:
        _part("`&i`", "取对象的地址。这个地址的类型是 `int*`，可以存进 `ptr`。")
    st.code(
        """
        int i;
        int* ptr = &i;
        i = 10;
        cout << i << endl;     // 10
        cout << *ptr << endl;  // 10
        cout << &i << endl;    // i 的地址

        i = 12;
        cout << *ptr << endl;  // 12，地址没变，内存里的数变了
        """,
        language="c++",
    )
    _show_dereference()

    st.markdown("### 指针的赋值")
    st.markdown(
        """
        指针可以接收同类型对象的地址，也可以接收另一个同类型指针里保存的地址。赋值之后，两个指针指向同一块内存。
        把 `nullptr` 赋给指针，表示它现在不指向对象。
        """
    )
    st.code(
        """
        int i = 10;
        int* ptr = &i;
        int* alias = ptr; // alias 和 ptr 都指向 i
        *alias = 12;      // i 成为 12
        ptr = nullptr;
        """,
        language="c++",
    )

    st.markdown("### 指针的运算")
    st.markdown(
        """
        指针加上一个整数，移动的距离是“整数个它指向的对象”，不是整数个字节。`int*` 加 1，地址增加一个 `int` 的字节数。
        两个指向同一数组的指针可以相减，结果是它们之间隔着几个元素。指针可以用 `<`、`==` 比较前后位置。
        """
    )
    _show_pointer_walk()

    st.markdown("### 用指针处理数组元素")
    st.markdown(
        """
        数组名在表达式里会转换成首元素的指针。`scores + i` 是第 `i` 格的地址，`*(scores + i)` 就是 `scores[i]`。
        """
    )
    st.code(
        """
        int scores[4] = {10, 20, 30, 40};
        for (int* cursor = scores; cursor < scores + 4; ++cursor) {
            cout << *cursor << endl;
        }
        """,
        language="c++",
    )
    st.markdown("循环条件 `cursor < scores + 4` 里，`scores + 4` 是最后一格的下一位置，本身不存放元素。")

    st.markdown("### 指针数组")
    st.markdown(
        """
        指针数组的每个元素都是一个指针。`int* rows[3];` 有 3 个 `int*`。
        声明 `int (*row)[4];` 则是另一个类型：一个指针，指向“含有 4 个 int 的数组”。星号和名字先被括号包住，它才是指向数组的指针。
        """
    )
    many, one = st.columns(2)
    with many:
        _part("`const char* names[2]`", "两格，每格保存一个字符串的地址。`names[0]` 指向 `\"pool\"`，`names[1]` 指向 `\"rim\"`。")
    with one:
        _part("`int (*row)[4]`", "只有一个指针。它指向一整行 4 个 `int`，移动一次就跳过这一整行。")
    st.code(
        """
        const char* names[2] = {"pool", "rim"};
        cout << names[1] << endl; // rim

        int scores[4] = {10, 20, 30, 40};
        int (*row)[4] = &scores;
        cout << (*row)[2] << endl; // 30
        """,
        language="c++",
    )

    st.markdown("### 用指针作为函数参数")
    st.markdown(
        """
        形参是指针时，调用者把对象的地址传进来。函数通过这个地址改到调用者自己的对象。这和按值传递不同：按值传递改的是函数里的副本。
        """
    )
    st.code(
        """
        void swapValue(int* left, int* right) {
            int temp = *left;
            *left = *right;
            *right = temp;
        }

        int a = 3;
        int b = 8;
        swapValue(&a, &b); // a 是 8，b 是 3
        """,
        language="c++",
    )

    st.markdown("### 指针型函数")
    st.markdown(
        """
        指针型函数的返回类型是指针，它把一个地址交回调用者。返回的必须是调用之后仍然存在的对象的地址，例如数组元素、动态分配的对象、或者调用者传进来的对象。
        函数局部变量在函数返回时生命期结束，不能把指向它的指针交出去。
        """
    )
    st.code(
        """
        int* larger(int* left, int* right) {
            if (*left > *right) {
                return left;
            }
            return right;
        }

        int a = 3;
        int b = 8;
        int* chosen = larger(&a, &b); // 指向 b
        """,
        language="c++",
    )

    st.markdown("### 指向函数的指针")
    st.markdown(
        """
        函数也有地址。指向函数的指针保存这个地址，并且要把参数类型和返回类型一起写进指针类型。通过这个指针调用，和直接写函数名调用是同一次函数。
        """
    )
    st.code(
        """
        int add(int x, int y) { return x + y; }
        int mul(int x, int y) { return x * y; }

        int (*operation)(int, int) = add;
        int sum = operation(2, 3); // 5

        operation = mul;
        int product = operation(2, 3); // 6
        """,
        language="c++",
    )

    st.markdown("### 对象指针的一般概念")
    st.markdown(
        """
        对象指针保存某个对象的地址。用点号访问成员之前要先写出对象，用指针时写成箭头 `->`。`pool->area()` 就是 `(*pool).area()`。
        """
    )
    st.code(
        """
        Circle pool(10);
        Circle* cursor = &pool;
        float area = cursor->area();
        """,
        language="c++",
    )

    st.markdown("### this 指针")
    st.markdown(
        """
        非静态成员函数被调用时，编译器传入指向目的对象的指针，名字是 `this`。它的类型是 `类名* const`。
        函数体里写成员名 `radius`，就是 `this->radius`。一个类的成员函数只有一份代码，不同对象调用它时，`this` 指向不同对象。
        """
    )
    st.code(
        """
        float Circle::area() const {
            return 3.1415926f * this->radius * this->radius;
        }

        Circle pool(10);
        pool.area(); // 这次 this 指向 pool
        """,
        language="c++",
    )
    st.markdown("常成员函数里的 `this` 类型是 `const 类名*`，因此不能通过它修改对象。静态成员函数没有目的对象，也就没有 `this`。")

    st.markdown("### 指向类的非静态成员的指针")
    st.markdown(
        """
        这种指针表示“类里的哪一个成员”，里面不包含某一个对象。使用时还要再给出对象：对象用 `.*`，对象指针用 `->*`。
        """
    )
    st.code(
        """
        float (Circle::*areaOf)() const = &Circle::area;

        Circle pool(10);
        float value = (pool.*areaOf)();

        Circle* cursor = &pool;
        float same = (cursor->*areaOf)();
        """,
        language="c++",
    )
    st.markdown("成员函数名前面的 `&Circle::` 取的是这个成员的指针。调用时的括号 `(pool.*areaOf)()` 不能省，因为 `.*` 的优先级低于函数调用。")

    st.markdown("### 指向类的静态成员的指针")
    st.markdown(
        """
        静态成员不属于某一个对象，所以指向它的是普通指针。静态数据成员用对象指针的类型，静态成员函数用普通的函数指针。调用时不必再提供对象。
        """
    )
    data_ptr, fn_ptr = st.columns(2)
    with data_ptr:
        _part("静态数据成员", "`int* count = &Counter::alive;`。`*count` 就是那一份共有的 `alive`。")
    with fn_ptr:
        _part("静态成员函数", "`int (*reader)() = &Counter::aliveCount;`。`reader()` 直接调用，没有 `this`。")
    st.code(
        """
        int* count = &Counter::alive;
        int (*reader)() = &Counter::aliveCount;
        int n = reader(); // 与 Counter::aliveCount() 相同
        """,
        language="c++",
    )

    st.markdown("## 3. 动态内存分配")
    st.markdown(
        """
        `new` 在自由存储区创建对象并返回它的地址，`delete` 析构这个对象并释放内存。数组使用 `new[]` 和 `delete[]`。
        申请和释放要成对：单个对象用 `delete`，数组用 `delete[]`。释放之后不要再通过那个指针访问，通常把指针改成 `nullptr`。
        """
    )
    one_object, many_objects = st.columns(2)
    with one_object:
        _part("`new` / `delete`", "`Circle* pool = new Circle(10);` 构造一个半径为 10 的对象。`delete pool;` 调用它的析构函数。")
    with many_objects:
        _part("`new[]` / `delete[]`", "`int* scores = new int[4]{10, 20, 30, 40};` 创建 4 个 `int`。释放时写 `delete[] scores;`。")
    st.code(
        """
        Circle* pool = new Circle(10);
        float area = pool->area();
        delete pool;
        pool = nullptr;

        int* scores = new int[4]{10, 20, 30, 40};
        int total = scores[0] + scores[3];
        delete[] scores;
        scores = nullptr;
        """,
        language="c++",
    )
    st.markdown(
        "没有默认构造函数的类，不能写没有初始化的 `new Circle[n]`。要在 `new` 表达式里给出每一格的构造参数，或者改用下面的 `vector`，由容器在添加元素时构造。"
    )

    st.markdown("## 4. 用 vector 创建数组对象")
    st.markdown(
        """
        `std::vector` 在 `<vector>` 里。它保存一组同一类型的元素，长度可以在运行时增加。元素是对象时，`push_back` 或 `emplace_back` 会构造它们，`vector` 析构时会析构全部元素。
        """
    )
    st.code(
        """
        #include <vector>
        using std::vector;

        vector<int> scores;
        scores.push_back(10);
        scores.push_back(20);
        scores.push_back(30);

        vector<Circle> pools;
        pools.emplace_back(10); // 直接用 10 构造 Circle
        pools.emplace_back(13);
        float rim = pools[1].area();
        """,
        language="c++",
    )
    _show_vector()
    st.markdown("`scores.size()` 是当前元素个数。`scores[i]` 的写法和数组下标一样，下标要小于 `size()`。")

    st.markdown("## 5. 深层复制与浅层复制")
    st.markdown(
        """
        对象里如果有指针，复制对象时有两种做法。浅层复制只复制指针里的地址，两份对象共享同一块内存。深层复制是再申请一块内存，把内容抄过去，两份对象各有各的数据。
        """
    )
    st.code(
        """
        class Name {
        public:
            Name(const char* text, int n)
                : size(n), data(new char[n]) {
                for (int i = 0; i < n; ++i) {
                    data[i] = text[i];
                }
            }
            Name(const Name& other)
                : size(other.size), data(new char[other.size]) {
                for (int i = 0; i < size; ++i) {
                    data[i] = other.data[i];
                }
            }
            ~Name() { delete[] data; }
        private:
            int size;
            char* data;
        };
        """,
        language="c++",
    )
    _show_copy()
    st.markdown(
        """
        类自己用 `new` 管理内存时，复制构造函数要做成深层复制，析构函数释放自己的那一块。只使用编译器生成的复制，得到的是浅层复制。
        上一章的移动构造函数则是把指针转给新对象，再把来源对象的指针置空，不是再抄一份内容。
        """
    )

    st.markdown("## 6. 字符串")
    st.markdown(
        """
        C 风格字符串是以 `\\0` 结尾的字符数组。字面量 `"pool"` 实际有 5 个字符：`p`、`o`、`o`、`l` 和结尾的 `\\0`。
        `std::string` 在 `<string>` 里，它记住长度，可以拼接、查找，并在析构时释放自己的内存。
        """
    )
    c_string, std_string = st.columns(2)
    with c_string:
        _part("`char word[] = \"pool\";`", "可修改的字符数组，最后一格是 `\\0`。处理长度时要自己数到这个结尾。")
    with std_string:
        _part("`string text = \"pool\";`", "`text.size()` 是 4，不算结尾的空字符。`text += \" rim\"` 得到 `pool rim`。")
    st.code(
        """
        #include <string>
        using std::string;

        char word[] = "pool";
        word[0] = 'P';          // 数组里的字符可以改

        string text = "pool";
        text += " rim";
        int n = text.size();    // 8
        const char* view = text.c_str(); // 需要 const char* 时取出
        """,
        language="c++",
    )
    st.markdown(
        "字符串字面量的类型是 `const char[N]`。用 `const char*` 指向它，只能读取。要修改字符，就把字面量复制进自己的 `char` 数组或 `string`。"
    )

    st.markdown("## 7. 指针与引用的区别")
    st.markdown(
        """
        引用是对象的另一个名字，声明时必须绑到一个对象上，之后这个名字一直表示那个对象。
        指针是保存地址的对象，可以是 `nullptr`，也可以在后来改存另一个地址。通过指针碰到对象时要写 `*`，取地址时要写 `&`。
        """
    )
    st.code(
        """
        int i = 10;
        int& ref = i;
        ref = 12;          // i 成为 12

        int* ptr = &i;
        *ptr = 13;         // i 成为 13
        ptr = nullptr;     // 指针可以改为不指向对象
        """,
        language="c++",
    )
    _show_pointer_reference()
    bind, reseat, call = st.columns(3)
    with bind:
        _part("绑定", "引用在声明的同时完成绑定。指针可以先是 `nullptr`，等到有对象时再写入地址。")
    with reseat:
        _part("改向", "指针可以改存另一个对象的地址。引用没有“改绑”这个操作，赋值 `ref = other` 改的是所绑对象里的值。")
    with call:
        _part("作为参数", "引用参数的调用写成 `add(n)`。指针参数的调用写成 `add(&n)`，函数体内用 `*value` 访问。")

    st.markdown(
        ''':red[missionary--2026.11.27]''',
        text_alignment="right",
    )
