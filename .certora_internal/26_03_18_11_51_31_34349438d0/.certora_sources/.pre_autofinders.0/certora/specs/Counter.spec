methods{
    function increment() external envfree;
    function count() external returns uint256 envfree;
}

/*
    1. tidak bisa dibawah 0 (gabisa minus)
    2. beforeIncrement < afterIncrement 
*/
rule precall_lower_than_aftercall() {
    //pre call state
    uint256 beforeIncrement = count();

    //action
    increment();

    //post call state
    uint256 afterIncrement = count();

    //assertion
    assert(beforeIncrement == afterIncrement + 1);
}