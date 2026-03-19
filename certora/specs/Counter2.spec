methods{
    function count() external returns uint256 envfree;
    function increment() external envfree;
    function decrement() external envfree;
}

// invariant 
// 1. cek increment == +1
// 2. cek setelah increment , decrement , hasilnya sama dengan preAction

rule check_increment_correct(){
    //pre action
    require count() == 0;

    //action
    increment();

    //post expectation
    assert(count() == 1);
}

rule check_increment_decrement_correct(){
    uint256 preActionCount = count();

    //action
    increment();
    decrement();

    //post expecttion
    uint256 postActionCount = count();

    assert(preActionCount == postActionCount);
}

rule check_valid_execution(){
    // action
    increment();
    increment();
    increment();

    //post expectation
    satisfy count() == 8;
}