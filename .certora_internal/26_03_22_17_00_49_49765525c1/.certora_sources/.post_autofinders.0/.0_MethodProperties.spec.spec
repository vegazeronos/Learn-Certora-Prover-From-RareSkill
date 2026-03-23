rule check_integrity_token(env e, method f, calldataarg args){
    mathint totalSupplyBefore = totalSupply(e);

    f(e,args);

    mathint totalSupplyAfter = totalSupply(e);
    if(f.selector == sig:mint(address,uint256).selector){
        assert (totalSupplyBefore <= totalSupplyAfter, "Total Supply After should be more than Total Supply Before");
    }else if(f.selector == sig:burn(uint256).selector){
        assert (totalSupplyBefore >= totalSupplyAfter, "Total Supply After should be less than Total Supply Before");
    }else{
        assert (totalSupplyBefore == totalSupplyAfter, "Total Supply After should be the same Total Supply Before");
    }
}

rule check_integrity_token_without_view_function(env e, method f, calldataarg args) filtered{ f -> !f.isView } {
    mathint totalSupplyBefore = totalSupply(e);

    f(e,args);

    mathint totalSupplyAfter = totalSupply(e);
    if(f.selector == sig:mint(address,uint256).selector){
        assert (totalSupplyBefore <= totalSupplyAfter, "Total Supply After should be more than Total Supply Before");
    }else if(f.selector == sig:burn(uint256).selector){
        assert (totalSupplyBefore >= totalSupplyAfter, "Total Supply After should be less than Total Supply Before");
    }else{
        assert (totalSupplyBefore == totalSupplyAfter, "Total Supply After should be the same Total Supply Before");
    }
}

rule totalSupplyIntegrityCheck(env e, method f, calldataarg args) filtered {
    f -> !f.isView
} {

    // Step 1: Record initial state
    mathint supplyBefore = totalSupply(e);

    // Step 2: Execute an arbitrary function
    f(e, args);

    // Step 3: Record updated state
    mathint supplyAfter = totalSupply(e);

    // Step 4: Function-specific assertions
    if (f.selector == sig:mint(address,uint256).selector) {
        assert supplyAfter >= supplyBefore, "Total supply should not decrease after mint()";
    } 
    else if (f.selector == sig:burn(uint256).selector) {
        assert supplyAfter <= supplyBefore, "Total supply should not increase after burn()";
    } 
    else {
        assert supplyAfter == supplyBefore, "Total supply must remain unchanged for other function calls";
    }
}